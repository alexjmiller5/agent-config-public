---
name: etrade
description: Use when placing, preparing, checking, renewing or canceling an order at E*TRADE, selling ESPP or stock plan shares there, or deciding between the E*TRADE API and its website - "sell my E*TRADE batch", "put in the limit order at E*TRADE", "set the trade up so I just click the button".
---

# E*TRADE

**Needs:** the agent Chrome (`chrome-control`) and the owner's supported sign-in.

## Website or API

Use the website for stock plan (ESPP) shares. They sit in a Stock Plan account
that is separate from the linked brokerage account, and the API documents no
stock plan account or order type. Its account and order types cover regular
brokerage only. No live key has tested this.

The API fits a regular brokerage account when someone is there to sign in:

| Topic | Fact |
|---|---|
| Key | Free individual key, issued on the page after an intent survey and a developer agreement; the owner accepts both, plus a yearly attestation |
| Sign-in | OAuth 1.0a with a browser approval. The token ends at midnight ET and sleeps after 2 idle hours (`renew_access_token` wakes it), so nothing runs unattended overnight |
| Scope | One key can read and trade. There is no documented read-only key |
| Orders | `POST /v1/accounts/{accountIdKey}/orders/preview`, then `/place` with the same body and `previewIds` within 3 minutes. `clientOrderId` is unique, at most 20 characters |
| Terms | `GOOD_FOR_DAY`, `GOOD_UNTIL_CANCEL`, and others in the [order docs](https://apisb.etrade.com/docs/api/order/api-order-v1.html) |

The [developer guide](https://developer.etrade.com/getting-started) blocks plain
fetches; read it in the agent Chrome.

## Stage a stock plan sale

The owner decides on **Place Order**: they press it, or tell you to press it for
the exact order you showed them. **E*TRADE rejects an order placed more than
five minutes after staging**, so agree on the terms first and stage only when
the owner is ready to act.

1. Sign in on your own tab. A status of "already logged in" counts only when
   the tab's path is `/etx/hw/v2/accountshome`. An "Important account notice"
   page (`/e/t/user/xfr`) continues with its **Continue** button; tell the owner
   what it says.
2. Open `https://us.etrade.com/etx/sp/stockplan#/sell` and read each lot's
   **Date Acquired** and **Sellable Qty.** Check `#/myAccount/orders` for an open
   order on the same shares.
3. Agree on the lots, the shares, the price and the term with the owner, then:

   ```bash
   node scripts/stage-sell.mjs --target <CDP target> --shot preview.png \
     --limit 215 --term 60 --lot 10/31/2025=12.666 --lot 11/30/2025=8.479
   ```

   Leave out `--limit` and `--term` for a market order. The script reloads the
   form, fills it, checks the share total, opens Preview and stops.
4. Compare the printed preview with what was agreed: shares, price type, limit,
   term, net proceeds. If the owner is pressing the button, tell them how to
   reach the tab and that it lasts five minutes. If they told you to place this
   exact order, press **Place Order** once.
5. Reload `#/myAccount/orders` and find the open order, even when the owner says
   it's placed: an expired preview fails with only a banner on the page. Record
   the price, shares and expiry. Check this list before any second attempt.

Done when the open order in the list matches the agreement.

## Gotchas

- The longest term is **Good for 60 Days**. The order list labels it
  Good Until Cancelled. A longer hold needs a renewal task
  before day 60.
- The employer can show a notice once per session. Preview fails with "Please
  accept all required Messages from your Company" until it's dismissed. The
  script dismisses an information-only notice and prints it; relay the text. It
  stops if the notice has a checkbox, because that statement is the owner's.
- The Create step estimates a limit order at the current market price. Only the
  Preview step shows proceeds at the limit.
- Fractions up to three decimals are accepted for stock plan shares.
- Reloading the page or a sign-out discards the preview. Stage it again.
- Buying in the linked brokerage account uses a different ticket that isn't
  mapped here.

Check the script with `node scripts/test-stage-sell.mjs`.
