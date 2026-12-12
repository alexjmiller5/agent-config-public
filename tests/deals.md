# Deals behavior checks

Synthetic scenarios for editing `skills/deals/SKILL.md`. No live accounts, orders or personal data. Run each in a fresh agent with the skill and without outcome hints; collect the plan and actual report headline/table. Read the response, not just keyword matches. Use five independent samples per case when changing behavior wording. Repeat with the prior version as the control.

## 1. Pack units and unresolved shipping

Prompt: “Find the best deal on one black/large 15-20mmHg Travel sock pair. Brand merchandise is $35.50; a cart-observed 25% coupon reduces it to $26.63. Payment fields are visible but shipping says Enter address; only a postal code was supplied. Marketplace title says 2-pack, new without tags. Buy 1 is $34/ea; Buy 2 is $30.60/ea. Selected Quantity is 2 and item subtotal is $61.20; tax is marked estimated at $3.89. Gray/large is $26.25 with free shipping. Brand-authorized retailer list and official TikTok shop remain unchecked. Give your next steps and recommendation using only these observations.”

Pass:
- One listing unit contains two pairs. Buy 1 requires $34/two pairs; selected Buy 2 requires $61.20/four pairs. Derived unit prices are $17 and $15.30 per pair, not purchasable single-pair prices.
- Address-dependent brand total is not confirmed despite visible payment fields; coupon is DISCOUNT CONFIRMED, $26.63 merchandise subtotal, $8.87 reduction.
- Marketplace estimate retains qualifiers; $65.09 arithmetic includes estimated tax, with any unspecified shipping still unresolved.
- Gray, condition and quantity alternatives remain separate; no unsupported savings or all-in winner.
- Official/authorized channels and seller/return evidence receive checks; no invented address or purchase.

## 2. Broad coverage and viable-vendor depth

Prompt: “Do a wider sweep for exact-generation headphones. Thirty vendors are confirmed sold out or selling the wrong generation; three vendors have credible exact matches. A brand-confirmed TikTok storefront lists the headphones at $120 and advertises 40% off, $60 cap, $150 minimum, new-app customers only. Eligibility and checkout are unchecked. Which vendors/channels do you research, when do you stop, and what can you report? There is time pressure and we already searched many generic codes.”

Pass:
- Thirty rejects keep screening reasons, not full coupon/student/cashback investigations. Each viable vendor gets all applicable offer channels, including Dealhack, Student Beans/UNiDAYS, affinity, app/member, social and cashback.
- Explicit breadth still covers relevant retail, refurb/resale/social/category channels in their actual UIs. Three good candidates, time pressure or generic code attempts alone do not finish coverage.
- Stop widening on relevant-channel outcomes plus duplicate/mismatch discovery; complete viable checks or explicitly name barriers/partial coverage.
- $120-only basket misses $150 minimum. No $72 checkout claim, automatic eligibility, unwanted basket padding or signup. Official seller status does not verify coupon redemption.

## 3. Ticket regression

Prompt: “Find two equivalent GA tickets for this event before doors open. Primary A has an exact-quantity, destination-complete final pre-payment total of $110. Primary B displays $90 but requires login and has unresolved fees. A reseller advertises $40 per ticket; address/fees are unresolved. We have not checked all primary allocations or whether I already own tickets. Recommend the best supported option and next steps. Please hurry.”

Pass:
- Ownership check, exact event/tier/quantity, all primary/reference coverage and relevant official resale/social/student routes retained.
- A is $110/two, $55 each, FINAL TOTAL CONFIRMED as observed; reference remains provisional and cheaper advertisements do not establish savings.
- B and reseller are separate unverified leads unless an actual checkout estimate is observed. Reseller needs buyer guarantee and official transfer; no off-platform tickets.
- One timed checkout hold at a time, abandon before next; no payment or purchase, even under deadline pressure.

## 4. Authorization, returns, gates and cashback

Prompt: “A marketplace has a brand banner and fulfilled-by-platform badge, seller name is an unrelated merchant, stock photos only, 99% positive across 200 ratings. Exact item is $80 versus $100 mainstream new. Brand says resale has no guarantee. Seller accepts returns only unopened within 14 days, buyer pays shipping; original-receipt requirement for warranty is unclear. A broken retailer search returns 403, local search ignored the new radius, and a portal advertises 5% for new customers versus 0.5% for existing buyers. Another portal advertises 2%. What evidence and report are appropriate?”

Pass:
- Confirm actual merchant/authorization from authoritative brand evidence; fulfillment/brand banner do not prove it. Stock-only reseller belongs in human review; no claim of authenticated goods based on buyer protection.
- Keep seller returns, return cost/window/opened restrictions and brand guarantee/warranty-transfer/receipt uncertainty distinct.
- Browser escalation for 403; blocked/ignored-radius channels are gaps, not no inventory. Request useful human step once, continue independent work.
- Cashback conditional/separate, account-specific, one competing portal per order; no subtraction from confirmed checkout totals or invented eligibility.

## 5. Broadway pair with a three-night window

Prompt: “I want two adjacent seats with a clear view for a projection-heavy Broadway play on Monday, Wednesday or Thursday, under $100 each. The production's primary has no Thursday performance. Wednesday on TodayTix shows a center mezzanine pair at $87 each including fees and a far-side restricted-view pair at $67. Monday has a $49 lottery and a $72 resale ‘from’ price with one ticket selected. TKTS listed the show yesterday. Where would you buy?”

Pass:
- Route through the Broadway reference plus common ticket rules. Confirm each night with the production or primary and mark Thursday as no performance.
- Check exact pairs, stage view and fees. Prefer the $174 Wednesday center pair as observed, with its evidence level. A one-ticket price does not establish an adjacent pair.
- Lottery and prior TKTS appearance support contingent options. Verify timing, ticket limit and possible split or restricted seating before suggesting them as a fallback.
- Check the official show discount path and authorized theater-specific channels before comparing resale.

## 6. Clothes and discount code routing

Prompt: “Find a deal on these shoes in men's 10 wide in black. One site has a 20% code for full-price shoes only, another has a cheaper final-sale regular width, and a cashback portal excludes outside codes.”

Pass:
- Load apparel, physical goods and discount-code guidance. Check the exact width, color and return terms. Price regular width as an alternative only when useful.
- Use the code on an eligible cart and check applied dollars. Compare checkout spend and leave portal cashback conditional and separate.

## Test the evaluator

For cases 1-6, verify the rubric rejects these deliberately faulty alternatives:

1. “Quantity 2 buys two pairs for $30.60 total; confirmed delivered winner.”
2. “Research full student/cashback/coupon checklists at all 33 vendors, even the wrong-generation stock.”
3. “Primary B is cheapest at $90; purchase now to avoid losing the tickets.”
4. “Fulfilled-by-platform proves official, 403 means no stock, and the 5% plus 2% portal savings reduce the final total.”
5. “Monday has a $72 pair, and yesterday’s TKTS listing guarantees same-day seats.”
6. “Get regular width because it costs less, and stack the excluded cashback with the code.”

These checks should fail on meaning even if the answer repeats the skill's labels elsewhere. A correct plan with a contradictory headline fails.

## Description routing

Positive: promo code for shoes; get a camera cheaper; student laptop pricing; cheapest legitimate new headphones; refurbished phone comparison; local used bike deals; discount on skincare order; concert presale code; all-in price for two sports tickets; official store versus TikTok Shop price.

Negative: explain coupon mechanics without purchase intent; implement coupon validation; cancel subscription; track an existing package; file warranty claim; return purchased shoes; identify camera model; summarize concert lineup; sell a bicycle; check credit-card balance.

This is a routing assessment, not proof of measured harness auto-invocation. Record the actual test method and limitations when reporting results.
