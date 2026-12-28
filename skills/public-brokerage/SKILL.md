---
name: public-brokerage
description: Use when working with Public.com brokerage accounts through its official Public CLI or REST and streaming APIs, including balances, transaction history, quotes, tax lots, order previews, execution, and reconciliation.
---

# Public Brokerage

## Choose the interface

Prefer the official `publicdotcom-cli` (`public`) and its machine-readable
`--json` output. Confirm the installed command and flags with `--help`.
Use the official API for endpoints or fields the installed CLI lacks. Check
the current endpoint schema, account entitlements, pagination, error
behavior and examples before use. The [API reference](https://public.com/api/docs)
indexes the supported capabilities, including order and trade WebSockets.
Keep the same account, order policy and approval requirements across both
interfaces. A documented capability and a successful authenticated live check
are different evidence.

- [CLI guide](https://public.com/api/docs/templates/publicdotcom-cli)
  and [command and JSON payload reference](https://github.com/PublicDotCom/publicdotcom-cli).
- [Authorization and endpoints](https://public.com/api/docs),
  [order schema](https://public.com/api/docs/resources/order-placement/place-order),
  [preflight](https://public.com/api/docs/resources/order-placement/preflight-single-leg),
  [exact tax-lot sales](https://public.com/api/docs/templates/tax-lot-selling),
  and [order streaming](https://public.com/api/docs/streaming/order-updates).
- [Individual API program terms](https://public.com/disclosures/individual-api-program).

Use the environment's managed installation and credential setup. Verify the
account using `public accounts list` and pass its explicit ID to
account-scoped commands. Inject the broker credential through the approved
secret store at runtime. Keep tokens and raw account payloads out of chat,
logs, shell arguments, and source control. If the credential has trade
authority, restrict collection jobs to read operations in their invocation.
Help output and auth failures are never evidence of an empty account.

## Read and reconcile

| Need | Start with |
|---|---|
| Account cash, positions and open orders | `public --json portfolio show` |
| Settled history and transaction identifiers | `public --json history list --page-size 25` |
| Prices | `public --json market quotes SYMBOL` |
| Open tax lots | `public --json taxlots list` or `public --json taxlots symbol SYMBOL` |
| Order state | `public --json order get ORDER_ID` and `public --json order search` |

Follow vendor pagination until the requested history window is complete.
Keep stable transaction IDs and distinguish activity, order events, and
portfolio snapshots. A position appearing after transfer does not prove its
cost basis has arrived. Verify lots against the broker record before using
them for a sale. For streaming, reconcile with the current order state on
connect and after reconnect because events are not replayed.

## Preflight and execute

Preflight the actual JSON payload with
`public --json order preflight-single --file order.json`. Review the account,
side, symbol, size, price limit, session, time in force, maximum cost, and any
tax-lot IDs with the user. For a cash-only ETF buy of a set number of shares
use a regular-session limit order and send `useMargin: false`. Use current broker quotes and
budget against settled cash after open orders and fees. Preflight does not
place a trade or guarantee broker acceptance. Keep private payloads in a
private operational location.

**To invest a whole cash balance in an ETF, order by dollar amount:**
`orderType: MARKET`, `amount: "<all settled cash>"`, `timeInForce: DAY`,
`useMargin: false`, no `quantity`, during regular hours. It buys fractions and
leaves $0. A share count sized from a limit price leaves cash behind whenever
the fill beats the limit. Tell the user it has no price ceiling, and use a
limit order when they want one, naming the cash it may leave.

For equity sales targeting specific lots, use broker-returned
`taxLotId` values and quantities in `taxLotMatchingInstructions` in both the
preflight and eventual placement payload. Check the current request limits.
The investing workflow owns candidate selection and cross-account tax checks.

Submit the exact approved payload only after the relevant authorization
with `public --json order place --file order.json` or its API counterpart.
Persist the exact request, broker account and unique `orderId` before sending.
If the response is uncertain, look up the original ID first. If a retry is
appropriate, use the identical payload and ID, even if changing interfaces.
Track open and partial fills, and do not free reserved cash while status is
unknown. Report what actually filled, what remains open, and any remaining
cash. Keep records per Public's program terms.

Credits: [Public CLI](https://github.com/PublicDotCom/publicdotcom-cli)
(command conventions) and [Public Agent Skill](https://github.com/PublicDotCom/claw-skill-public-dot-com)
(broker operation and authentication reference).
