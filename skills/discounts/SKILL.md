---
name: discounts
description: Use when the user is about to buy something and wants it cheaper - "find a discount", "promo code for X", "any deals on this", "student discount", "price check", or links/names an item and wants the best legitimate price. Also for new, open-box, refurbished, used, local-market, and ticket deals or presale codes.
---

# Discounts

Find legitimate offers for the exact purchase. Search broadly, investigate viable matches deeply, and compare required spend.

Browser work uses **chrome-control**, loaded before the first browser action. Plain discovery may use web search/fetch. A fetch failure escalates to the real browser.

## Guardrails

- **Never complete a purchase.** Stop at payment details. Never enter card numbers, invoke wallets, trigger saved-payment autofill, or click a purchase/confirm/pay button. Do not bid, contact sellers, negotiate, or arrange pickup without explicit instructions.
- Use existing signed-in sessions where available. Do not create accounts, enroll in memberships/subscriptions, follow shops, join newsletters, or submit identity-verification forms. Gated offers stay conditional; ask for the necessary login or human step when useful.
- **Blocked is not absent.** A 403, CAPTCHA, empty fetch, broken search route, or rendering shell proves nothing about inventory. Check the real site in the browser, distinguish explicit no-results from partial inspection, and record concrete barriers. If the browser is blocked too, send the URL and ask the user to check the offer; continue independent research.
- Failed codes are discarded silently. A code gated before validation is **unverified**, not failed. Never invent an address, eligibility, shipping, tax, or a zero for an unknown fee.
- Use the evidence labels below. A confirmed coupon, official store, or displayed checkout estimate does not establish a confirmed final total.

## Workflow

### 1. Fix the purchase unit

Resolve exact model/SKU, generation, size/color/configuration, quantity, condition ceiling, destination, deadline, and pickup radius. Infer what the link already specifies; ask only for missing facts that affect the choice. Keep different colors, bundles, conditions, and local pickup as explicit alternatives.

**Record listing unit, contents per unit, cart quantity, and total physical quantity before comparing prices.** Inspect selected options and the active bulk tier, not just the title or largest price. “Each” refers to the seller's sale unit, which may itself be a pack. Cross-check the item subtotal against unit price × cart quantity before shipping/tax. Show required spend beside any derived per-item price.

Example: a 2-pack is $34 each for Buy 1, or $30.60 each for Buy 2. One listing unit buys two pairs for $34; two listing units buy four pairs for $61.20. The $30.60 tier is not the price of one pair or one pack bought alone. If title, selected option, photos, and cart disagree, resolve it before recommending.

### 2. Discover sellers, then screen candidates

Start with the brand's **authorized-retailer page**, official outlet/refurbished channels, and official marketplace/social storefronts linked by the brand. Then check mainstream new retail, Google Shopping and relevant category/region channels below. Aggregators are leads; verify the selected listing at its seller. Establish the cheapest credible mainstream new reference for the exact configuration, including Amazon only when the actual seller qualifies. Do not use MSRP, a crossed-out price, or a random third party as the reference. Until delivered totals are confirmed, label the reference provisional. Check Keepa/camelcamelcamel history when a matching ASIN is available.

On Amazon, eBay, Walmart Marketplace, Target Plus, TikTok Shop and similar platforms, read the actual **sold-by** merchant. A branded banner, fulfillment badge, or platform name is not proof of brand ownership or authorization. Confirm official stores from the brand's own site or other authoritative brand evidence.

Keep a discovery record per seller: URL, exact match/alternative/mismatch, stock, sale unit, condition, seller identity, displayed price, and access outcome. **Reject sold-out, mismatched, sketchy, or non-deliverable offers before deep coupon research.** They need the reason recorded, not a full student/cashback checklist. Reopen one only if a verified offer or acceptable substitute makes it viable.

For a normal price check, prioritize official sellers and the most plausible category channels. For an explicit broad sweep, search every relevant core/category channel in its own browser UI; retry useful SKU abbreviations or bundle variants. Adapt to the destination market. Do not open unrelated retailers solely to fill a checklist. Record partial catalogs, inaccessible local inventory and arrival/pickup timing honestly.

Parallel researchers may discover and screen independent channels in isolated browser tabs/groups. Give each the exact purchase unit, destination, seller criteria, evidence labels, and **blocked-is-not-absent** rule. Require raw outcomes and source URLs, never inferred absence. Coordinate checkouts serially.

### 3. Research discounts for every viable vendor

A new viable vendor gets its own offer sweep. Reuse a vendor's observed terms across listings, but verify each cart's eligibility. Keep this vendor-by-channel checklist in task notes:

| Channel | Required check |
|---|---|
| Official | Product/cart coupons, sale/outlet/refurbished prices, bundle tiers, shipping threshold, return costs, restocking fees, warranty transfer/original-purchaser/receipt requirements and authorization. Read who accepts returns, the window, worn/opened-item rules, and whether resale/retailer purchases lose the brand guarantee |
| Coupon/deal sources | Search `<vendor> promo code <current year>`; check Dealhack, RetailMeNot, Slickdeals and relevant Reddit threads. Treat aggregator claims as leads, then cart-test promising codes |
| Student/affinity | Search even when eligibility is unknown; check Student Beans, UNiDAYS, ID.me and applicable SheerID/brand programs. Distinguish a student discount from generic cashback. Reveal existing-account offers when accessible; no enrollment or document submission |
| App/new customer/member | Existing membership perks, app-only/new-user offers, clip-to-apply coupons and newsletter/referral offers. State eligibility and any extra purchase/recurring commitment; do not sign up to unlock it |
| Social/official storefront | Brand-linked TikTok Shop, Shop app storefront, Instagram bio/posts/highlights, live/creator offers, and existing newsletter offers when accessible. Confirm exact seller and SKU before testing |
| Cashback/payment offers | Rakuten, TopCashback, Capital One Shopping, ID.me and relevant regional portals; existing card-linked offers if accessible. Distinguish new/returning customers, eligible category, cap, coupon exclusions, payout form, and activation requirement |

Each cell records **checked** with URL and observed terms/no offer, **blocked** with barrier, or **not applicable** with a reason. A snippet alone does not confirm terms. Social-shop promotions may combine seller/platform/shipping coupons: inspect current stacking rules, minimum spend, maximum savings, region, expiry, app/live-only redemption and account eligibility; confirm the combination in checkout. Never assume a headline percentage applies to the whole order.

Compare combined and split orders when eligibility differs across items/passengers/legs, including extra shipping/fees and lost bundle/round-trip savings. Hold transport departure, stops, baggage, passenger count and fare conditions constant or disclose differences.

Cashback, rewards earned later, and gift-card rebates stay **separate from checkout totals**. Do not add competing portals together or presume tracking/payout. Existing store credit/gift-card balance is the user's money, not a discount.

### 4. Verify contenders and finish the coverage gate

Use the checkout protocol for the strongest exact candidates and every option presented as having a confirmed final total. An unavailable/gated candidate may still be reported as an explicitly unverified lead. Complete offer checks for every viable vendor actually compared; screened-out sellers need only their screening outcome.

Stop widening discovery after the requested relevant channels have outcomes and further searches produce duplicates or mismatches; finish outstanding viable-candidate checks. A cheaper direct price, many generic code attempts, or time pressure alone does not finish coverage. If access prevents completion, deliver the useful findings with named gaps and qualified conclusions. Never call a partial sweep exhaustive or the cheapest possible. Capture material defects/recalls, imminent models or buying-timing evidence when encountered, without starting unrelated research.

## Physical-goods channels

These are category-dependent starting points, not a mandatory tour of every store. Discover brand-authorized specialists first; verify current operation, stock, region and seller rather than assuming a listed channel carries the item.

| Channel | Examples |
|---|---|
| Mainstream new/discovery | Brand, authorized retailers, Amazon, Walmart, Target, Costco, Sam's Club, BJ's; Google Shopping and regional comparison engines for discovery |
| Official social/marketplace shops | Brand-confirmed TikTok Shop and Shop app storefronts; official Amazon/eBay/Walmart stores. Check platform-funded and seller-funded coupons separately |
| General resale/local | eBay, Facebook Marketplace, OfferUp, Craigslist, Mercari, Poshmark, Depop, Vinted, Grailed, Nextdoor; regional equivalents such as Kijiji, Gumtree, Kleinanzeigen or Leboncoin when relevant |
| Open-box/refurbished | Manufacturer-certified refurb and outlets (e.g. Apple, Dell, Lenovo), Amazon Resale/Used, Best Buy Open Box, Back Market, Woot, Walmart Restored, Newegg Refurbished, Swappa for eligible electronics |
| Outdoor/fitness/bikes | REI + Outlet + Re/Supply (check in-store/member access), Backcountry + Steep & Cheap, evo, Sierra, Dick's, Academy, Scheels, Decathlon; Pinkbike BuySell, SidelineSwap, Geartrade, Play It Again Sports; Rogue/Titan for fitness equipment |
| Tech | Best Buy, B&H, Adorama, Micro Center, Newegg, Costco, Woot, manufacturer education/outlet stores |
| Apparel/shoes/luxury | Nordstrom + Rack, Macy's, Bloomingdale's, SSENSE, END., ASOS, Zappos, 6pm, DSW, Foot Locker; The RealReal, Vestiaire Collective, ThredUp where category/size fits; StockX, GOAT and eBay-authenticated listings for eligible goods |
| Home/tools/kitchen | Wayfair, IKEA As-is, Williams Sonoma sale, Sur La Table, Home Depot, Lowe's, Harbor Freight, Costco, Target; compare freight, local pickup and return costs |
| Beauty | Authorized brand stockists, Sephora, Ulta, Dermstore, regional authorized pharmacies; scrutinize provenance and opened-item rules |
| Music | Reverb, Guitar Center Used, eBay, Facebook Marketplace, Craigslist |
| Collectibles/specialty | Whatnot, Etsy vintage, ShopGoodwill, GoodwillFinds, HiBid and specialist marketplaces; buyer fees, shipping, provenance and auction terms matter |

Use saved delivery location only when it matches the task. Verify local radius actually changed; an ignored location filter is a coverage gap. Local listings without checkout have **unverified final totals**, even when price and availability are observed. Keep new, refurbished/open-box, shipped used, and pickup options separate.

## Tickets

Same workflow, but the comparison unit is **a specific seat (section + row) or GA tier for that one event**, not a SKU - and the listed price is never the price.

**Quantity is part of the unit.** Set the site's quantity filter to the number the user needs before reading any price - listings and per-ticket prices change with it, and pairs that can't split will vanish or appear. Report fees-in **per ticket**, with the all-in total for the full quantity beside it.

**An event may have several primaries at different prices.** Promoters split inventory across ticketers, each with its own tiers and fees. Check the primary platforms below for the exact event; the venue's default link alone does not establish the cheapest primary.

**The reference price is the cheapest fees-in price across ALL primaries**, or face value if the event is sold out on every one. That's what "saves \$Z" is measured against.

**Check whether the user already owns tickets** before recommending a purchase. A logged-in platform page says so outright ("you have purchased tickets to this event") - lead with that instead of pricing them a duplicate.

**Rank tickets by final fees-in totals.** Advertised prices stay in separate unverified leads until checkout confirms all charges for the selected quantity.

Sweep in this order:

| Tier                       | Where                                                                                                                                 | Why                                                                                                                                |
| -------------------------- | ------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- |
| Official primary           | Ticketmaster / Live Nation, AXS, DICE, Eventbrite, **RA Tickets (ra.co)**, Tixr, Shotgun, Posh, **the venue's own box office**        | Each holds its own allocation at its own price - check them ALL, not just the one the venue links. Box office often sells fee-free |
| Official face-value resale | Ticketmaster Verified Resale, AXS Official Resale, DICE waiting list, RA resale queue, Eventbrite native resale, TicketSwap, Twickets | Safest tier and frequently the cheapest - capped at or near face value, transfers through the official app                         |
| Resale marketplaces        | TickPick, SeatGeek, StubHub, Vivid Seats, Gametime, Tixel, Lyte                                                       | Same seat is routinely cross-listed at different prices; check the same section+row across all of them                             |
| Broker aggregators | TicketsOnSale, Ticket Liquidator, TicketCity, MegaSeats, CapitalCityTickets, SuperSeats - storefronts on the same TicketNetwork-style exchange | They buy Google ads on the artist/venue name so they look official. Listings are pre-fee and ~30-35% lands only at checkout, so their listed price is meaningless - check them, take them to the payment screen, and expect them to lose |
| Scene-specific             | Resident Advisor (electronic/club), Posh (nightlife), CrowdVolt (raves/festivals), LineLeap (bar/club cover + line-skip), venue-specific apps                                | Where the inventory for that scene actually lives                                                                                  |

**Socials are the best code source for tickets.** Check the artist's, the venue's, AND the promoter's Instagram - bio/linktree, recent posts, and story highlights - plus their mailing list and the venue's site. Presale codes, promoter discount codes, and reduced-price early tiers are posted there and almost never appear on coupon sites. For club nights, also look for guest-list or reduced-before-a-certain-hour options.

**For a bar or club night the product may be cover, not a ticket.** LineLeap sells cashless cover, skip-the-line fast passes, drink specials and table service; compare those against the door cover and the guest-list/before-a-certain-hour options, never against a ticket price.

**Student:** many venues, festivals, and touring shows have a student GA tier - run the student channel above.

**Timing is part of the answer.** For non-sellouts, resale prices usually decay in the final 24-72 hours; for sellouts they climb. Say which way this event is trending and whether waiting is a bet worth taking.

**Ticket-specific omit (no exceptions):** any off-platform sale - Instagram DM, Facebook group, Craigslist, X, or a stranger offering a screenshot/PDF. A screenshot is not proof of ownership. Only platforms with a buyer guarantee AND official transfer qualify.

**Ticket carts place a timed hold on real inventory.** Read the fees-in total, then abandon the tab. **Fee-reading checkouts are serialized** - one open cart at a time, released before the next opens. Searching and price-scraping still parallelize; only the checkout step is single-file.

**Ticket listings are judged by platform, not by seller stats.** The seller-rating / photo / percent-of-retail rules below are for physical goods and don't apply here - resale sites expose none of them. For tickets: buyer guarantee + official transfer = show normally; off-platform = omit. Only genuinely odd listings (price far below every other listing, a platform with no guarantee) go to Needs human review. **Broker aggregators are the exception**: they carry a nominal guarantee but a pattern of late fees, non-delivery and denied entry, so one only ranks after its payment-screen total actually wins AND the delivery/transfer method is confirmed - otherwise it goes to Needs human review.

**Adjacent dates:** for a multi-night run, if another night of the same run is materially cheaper, surface it under Worth knowing - don't substitute it for the date the user asked for.

## Marketplace legitimacy rules

Physical goods only; tickets use the platform/official-transfer test above. Apply these to independent resellers, not confirmed brands or authorized retailers selling their own stock. A platform authentication service counts only if this exact listing is eligible; ordinary buyer protection is not authentication.

**Show normally** when all hold: platform buyer protection, seller ≥98% positive with ≥50 ratings, original photos, explicit acceptable condition, price ≥40% of credible mainstream new. Strong seller evidence still does not establish brand authorization or preserve a manufacturer guarantee.

**Omit entirely:** price <40% of new on counterfeit-prone goods (branded apparel/shoes, electronics/accessories, fragrance), seller <95% or a “not as described” pattern, off-platform payment requests, photo/spec mismatches, typosquat outlet sites, and off-platform ticket sales. If the user supplied an excluded listing, explain the exclusion in one line.

**Needs human review:** evidence between those thresholds, stock-only photos, few ratings or no comparable percentage, vague condition, unexplained 40-60%-of-new prices, or weak-protection/local marketplaces. No automatic conversion from star graphics to positive percentages. Separate buyer-protection claims from the seller's change-of-mind returns and manufacturer's warranty.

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
