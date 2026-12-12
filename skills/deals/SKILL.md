---
name: deals
description: Find deals, compare prices, hunt promo codes or check student discounts before buying. Use for Broadway, concert and other tickets, clothes and shoes, electronics, and other online or local purchases, including new, used, open-box and refurbished goods.
---

# Deals

Find legitimate offers for the exact purchase. Search broadly, investigate viable matches deeply, and compare required spend.

Browser work uses **chrome-control**, loaded before the first browser action. Plain discovery may use web search/fetch. A fetch failure escalates to the real browser.

## Choose the relevant reference

- [Broadway and Off-Broadway](references/broadway.md) for show calendars, sightlines, theater-specific ticket offers and last-minute options. Apply the shared [ticket rules](references/tickets.md) too.
- [General event tickets](references/tickets.md) for concerts, sports, festivals, nightlife and other admissions.
- [Physical goods](references/physical-goods.md) for retailers, resale, open-box and refurbished buying.
- [Apparel and shoes](references/apparel.md) for fit, store and resale checks. Apply the physical-goods rules too.
- [Discount codes](references/discount-codes.md) for finding and testing codes and checking offer eligibility. Use alongside the relevant purchase reference.

## Guardrails

- **Never complete a purchase.** Stop at payment details. Never enter card numbers, invoke wallets, trigger saved-payment autofill, or click a purchase/confirm/pay button. Do not bid, contact sellers, negotiate, or arrange pickup without explicit instructions.
- Use existing signed-in sessions where available. Do not create accounts, enroll in memberships/subscriptions, follow shops, join newsletters, or submit identity-verification forms. Gated offers stay conditional; ask for the necessary login or human step when useful.
- **Blocked is not absent.** A 403, CAPTCHA, empty fetch, broken search route, or rendering shell proves nothing about inventory. Check the real site in the browser, distinguish explicit no-results from partial inspection, and record concrete barriers. If the browser is blocked too, send the URL and ask the user to check the offer; continue independent research.
- Failed codes are discarded silently. A code gated before validation is **unverified**, not failed. Never invent an address, eligibility, shipping, tax, or a zero for an unknown fee.
- Use the evidence labels below. A confirmed coupon, official store, or displayed checkout estimate does not establish a confirmed final total.

## Workflow

### 1. Fix the purchase unit

Resolve the exact item or event, quantity, acceptable equivalents, location and deadline. For goods, record the listing unit, what each unit contains, and total physical quantity. For tickets, include performance time, seat quality and adjacency. Infer what the link already specifies; ask only for missing facts that affect the choice. Keep different colors, bundles, conditions, and local pickup as explicit alternatives.

### 2. Discover sellers, then screen candidates

Use the category reference for the buying channels. For branded goods, start with the brand's **authorized-retailer page**, official outlet/refurbished channels, and official marketplace/social storefronts linked by the brand. Then check mainstream new retail, Google Shopping and the relevant category and regional channels. Aggregators are leads; verify the selected listing at its seller. Establish the cheapest credible mainstream new reference for the exact configuration, including Amazon only when the actual seller qualifies. Do not use MSRP, a crossed-out price, or a random third party as the reference. Until delivered totals are confirmed, label the reference provisional. Check Keepa/camelcamelcamel history when a matching ASIN is available.

Keep a discovery record per seller: URL, exact match/alternative/mismatch, stock, sale unit, condition, seller identity, displayed price, and access outcome. **Reject sold-out, mismatched, sketchy, or non-deliverable offers before deep coupon research.** They need the reason recorded, not a full student/cashback checklist. Reopen one only if a verified offer or acceptable substitute makes it viable.

For a normal price check, prioritize official sellers and the most plausible category channels. For an explicit broad sweep, search every relevant core/category channel in its own browser UI; retry useful SKU abbreviations or bundle variants. Adapt to the destination market. Do not open unrelated retailers solely to fill a checklist. Record partial catalogs, inaccessible local inventory and arrival/pickup timing honestly.

Parallel researchers may discover and screen independent channels in isolated browser tabs/groups. Give each the exact purchase unit, destination, seller criteria, evidence labels, and **blocked-is-not-absent** rule. Require raw outcomes and source URLs, never inferred absence. Coordinate checkouts serially.

### 3. Check offers for viable sellers

Use [discount codes and offer research](references/discount-codes.md) for official offers, code sources, eligibility and exclusions. Use category-specific programs from the relevant reference before expanding to generic coupons.

Compare combined and split orders when eligibility differs across items/passengers/legs, including extra shipping/fees and lost bundle/round-trip savings. Hold transport departure, stops, baggage, passenger count and fare conditions constant or disclose differences.

Cashback, rewards earned later, and gift-card rebates stay **separate from checkout totals**. Do not add competing portals together or presume tracking/payout. Existing store credit/gift-card balance is the user's money, not a discount.

### 4. Verify contenders and finish the coverage gate

Use the checkout protocol for the strongest exact candidates and every option presented as having a confirmed final total. An unavailable/gated candidate may still be reported as an explicitly unverified lead. Complete offer checks for every viable vendor actually compared; screened-out sellers need only their screening outcome.

Stop widening discovery after the requested relevant channels have outcomes and further searches produce duplicates or mismatches; finish outstanding viable-candidate checks. A cheaper direct price, many generic code attempts, or time pressure alone does not finish coverage. If access prevents completion, deliver the useful findings with named gaps and qualified conclusions. Never call a partial sweep exhaustive or the cheapest possible. Capture material defects/recalls, imminent models or buying-timing evidence when encountered, without starting unrelated research.

## Checkout protocol and evidence labels

1. Exact item, selected variant, seller, sale unit and cart quantity; guest checkout where possible. Record pre-existing cart contents and preserve them.
2. Apply promising codes/offers, confirm acceptance and the actual summary reduction. Confirm any stacking and required quantity. An advertised percentage is not proof of savings.
3. Advance to the last screen before payment details are required. Read item subtotal, discounts, shipping, tax/duty and processing/delivery/payment fees. A payment section on the page does not itself establish a complete total: resolve address-dependent charges, and preserve any “estimated” qualifier.
4. Stop before entering or invoking payment. If login, app, full address, eligibility or payment-method selection gates the calculation, record that barrier. Ask for the necessary missing information once; continue independent work rather than fabricating it.
5. Record currency, destination/quantity used, source URL and observation time. Check arithmetic against the summary. Abandon checkout and restore only your cart additions before opening the next contender; coordinate this across researchers. Release ticket holds promptly.

Use these labels consistently in headlines, tables and notes:

| Label | What was observed | Allowed claim |
|---|---|---|
| **DISCOUNT CONFIRMED** | Exact cart accepted the offer and visibly reduced the summary | State the merchandise reduction/subtotal, with unresolved shipping/tax alongside. Not a confirmed all-in price |
| **CHECKOUT ESTIMATE** | Checkout displays an estimated charge or has incomplete address/fees | Quote the observed estimate, destination assumptions and missing components; final total remains unverified |
| **FINAL TOTAL CONFIRMED** | Final pre-payment screen has the exact purchase unit, destination, required fees, eligibility and applied discounts resolved, without remaining estimate qualifiers | Rank against other equivalent confirmed totals; show full required spend and derived per-unit price |
| **UNVERIFIED LEAD** | Listing price, advertised/gated offer, or local posted price only | Show observed amount and barrier in a separate leads/alternatives section; never rank it as a confirmed winner |

If no total qualifies, say **“No final total confirmed”**, then name the strongest observed option with its proper label. A working code never upgrades an incomplete total. An out-of-stock, quantity-mismatched or eligibility-unknown offer cannot be the actionable best. Compare like quantities/conditions; a cheaper unit price requiring extra packs does not silently beat the requested quantity. Savings use a comparable confirmed reference, or explicitly say “merchandise reduction”/“provisional reference.”

## Report

Lead with the result, then only decision-relevant contenders. Use the host's configured report destination (e.g. Verdict when required); otherwise report in chat. Keep detailed screening/channel logs in task notes, not the headline.

```text
Best confirmed total: <amount, vendor, exact quantity/config, route> (FINAL TOTAL CONFIRMED)
Reference: <comparable total and savings, or provisional reference with limits>
OR: No final total confirmed. Strongest observed option: <amount and evidence label>; <missing charges/barrier>.

| Required spend + per-unit price | Vendor/seller link | Unit × cart quantity / condition | Offer and eligibility | Evidence label | Returns/warranty |

Conditional leads / alternatives: gated offers, different configurations or larger bundles, clearly separated.
Needs human review: credible-but-incomplete seller evidence and what remains to check.
Cashback: separate conditional amount/rate, activation/exclusions; not subtracted from checkout total.
Worth knowing: material product/return/arrival/timing differences.
Coverage: browser-confirmed outcomes; separately blocked, partial and unchecked relevant channels.
```

Credits: OmarSaleh506/skills@shop-scout (seller-specific evidence and broad discovery followed by focused inspection), DaizeDong/shopping-aggregator@shopping-aggregator (research depth, checkout/cashback separation and explicit coverage gaps). Concepts adapted; no external text/code copied. See [TikTok Seller Academy](https://seller-us.tiktok.com/university/essay?knowledge_id=3684852088178446) for promotion mechanics.
