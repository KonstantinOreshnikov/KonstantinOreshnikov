# Amber Frontier 0.3.0 · League of Two Shores

Open index.html in a desktop browser. It works offline. Choose RU, EN or AZ. Start paused and choose 10× for one game hour per second. There is no simulation while closed.

## Moving from 0.1.1

Export JSON in the old game before changing files. Keep that file. Open 0.2.0, start paused if prompted, select Import and confirm replacement of the current campaign. When an existing save is visible in browser storage the new build reads amber2 first, then migrates amber1 without overwriting that key. File URLs may use separate browser storage. The old version cannot open a v2 export.

## A route to try

1. Build producers, barracks and an academy. Clear a den for renown. Recruit a baron and an escort.
2. Open Map and army → East. Select a marked site such as Ⅱ 3·4 and send your settlers. The new coast has four sites with +70/hour specialization and three dens. The starting continent retains the original four +35 sites. All intercontinental orders travel via the two marked ports and a six-tile crossing.
3. Select the source city in the top bar and open Trade. Each destination shows its current stocks. Choose a resource to ship 200. The amount leaves immediately. Each source supports one shipment at a time. Build a warehouse or spend stock if a delivery is waiting for room. A lost destination sends the cargo back if the source is still friendly.
4. The fair buys 250 units for 65, 80 or 95 gold. Each side may fill one order every twelve hours. City stocks remain local. The treasury and its hourly income cover all your cities.
5. Capture the rival capital with an escorted baron and a ram. A three-stage siege wins the military campaign. Eastern settlement is optional for military victory.

This is a development candidate. AI settlement and market priorities vary by seed. Ports use fixed travel times. There are no player-controlled ships, multiplayer or background servers. See QA-0.3.0.md.

## Map controls in 0.2.1

Scroll or swipe the map to pan. The two zoom buttons sit together above the map. The central percentage switches to a 50% overview. Use the workshop to select a building, then select a diamond or an advisor suggestion. The white corners identify the selected tile. The construction panel stays at the bottom on narrow screens. It shows the price before dispatching an order. A dark teal badge identifies your holdings, and red identifies hostile holdings and dens.

The save format is unchanged from 0.2.0. To move a campaign between downloaded HTML files, export JSON in the previous build, start paused in the new one, then import that file.

## League route

In 0.2.1 export a JSON file. In 0.3.0 choose Import in the footer, starting paused if required. The game checks amber3 before amber2 and amber1. The new save has four initially neutral relationships. Keep older exports if you plan to go back.

Choose a home city and open League, or select a free town on the region map. Each town needs a different resource. West offers Lind (wood) and Breck (stone). East offers Weir (iron) and Orin (food). A matching production building and 80 gold unlock a specialty with +40 output and 2 gold upkeep per hour. A town can serve one partner, and the city's caravan cannot carry both a diplomatic shipment and domestic cargo at once.

1. Give 200 of the matching resource. Trust rises to 1 on arrival.
2. Deliver another 350. Selling earns 220 gold once and resets trust. A pact costs 90 gold instead, gives 2 trust and earns 8 gold per hour after arrival.
3. Reach 20 renown with seven completed builds, including barracks and academy. Recruit one infantry escort and a baron. Settle across the strait and build for the second partner. No raid is required.
4. Maintain one pact per shore and spend 400 gold to found the league. Capture of the rival capital remains an independent route to victory.

Terminating a relationship clears trust without a refund. Specialization remains and can be changed for 80 gold when not bound. Loss of a source city ends its partnership and forfeits a pending diplomatic shipment. Free towns are neutral trading partners with fixed preferences, not additional military players.
