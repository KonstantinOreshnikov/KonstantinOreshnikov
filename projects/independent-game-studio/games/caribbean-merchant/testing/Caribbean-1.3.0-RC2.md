# Caribbean Merchant 1.3.0 RC2

Based on 6bd80466e35bf9a8a5524a0f898818131f7c56d1. Playable HTML commit db2e667120c2d07476b617c2f0f87df82d8f6471.
SHA-256 4678707e3c52874ec021126a0f437d5605514c1ee6e656a6da4557102c20aeb6

## Chart and market
- Added nautical grid, compass, sailing vessels, route contrast, larger measured labels and a gold home marker. On small screens drag the chart or switch to overview. All 15 ports remain in the picker.
- Moved status into a permanent row above the market. Moved saleable cargo up and enlarged trade controls. The leading trade suggestion is available below the mobile chart.
- Renamed the cumulative 50-unit purchase achievement in RU, EN and AZ. No threshold, reward, trade, raid or save schema change.

## QA
Chromium 133, offline file://, seed 121. PASS at 375×812 and 1280×900 in RU/EN/AZ. Ordinary Playwright clicks, native select, sale button hit test, reload. Rum ×70, 379 credits remaining, Havana to Nassau, 8473 after sale. No initial label intersections or document overflow in those six cases. Review14 2u shows the old floating notice over rum. In the paired captures the sale button was centered, so the old notice appeared lower. RC2 reserves space regardless of scroll position.

PASS both district routes, tender purchases, deadline, standard contracts, tactical success and defeat. Synthetic 1.2.1 RC2 save and 1.3.0 RC1 sealed shipment transferred via browser storage. Active shipment delivered in RC2.
PASS 720 days per interval via instrumented economy simulation. RC1 and RC2 match for visits every 45 days, every 120 days and absent, respectively 0/6/7 raids, 0/212/252 occupied days, max one at a time.
PASS one continuous fresh campaign using DOM button events and diagnostics for decisions. Merchant day 155 with 12 industrial ports and 15 regular contracts, Viceroy day 155 after changing ships, Admiral day 411 with 20 wins. All three victory flags persisted after reload.
Scope excludes physical devices, Windows, personal saves, all possible map arrangements and multi-seed balance.