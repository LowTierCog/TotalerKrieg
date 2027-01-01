# Totaler Krieg: MVP plan

How we build what [ww1-mod-design.md](ww1-mod-design.md) describes. The design doc says what the game should be; this file says what we do, in what order, and what is done.

**Goal:** an ugly but winnable game first. Polish and prose come after it plays.

## Ground rules

- **Player-facing writing is human-written.** Claude's text is a stub in this form, and nothing more:
  - *Simulates:* what the card or event stands for.
  - *Effect:* the mechanical change.
- Every stub gets a `# TODO(text)` comment in its `.dry` file, so searching for that lists what still needs writing.
- All tunable numbers live in one block. They are placeholders until phase 6.
- Work happens on a `ww1-mvp` branch. Pushing to `main` deploys publicly.

## Decisions

| Topic | Decision | Status |
|---|---|---|
| Name | Totaler Krieg | Agreed |
| Placeholder text | Stubs only, as above | Agreed |
| More cards than the brief | Yes | Agreed |
| Which cards | The 18 below | Proposed |
| Difficulty modes | One mode: 3-card hand, cards can be returned to hand, saving on (the base game's Normal) | Agreed |
| Allocation | Manpower and investment move only through cards; tabs are read-only | Proposed |
| Stockpile | Surplus armaments are stored. The army's own needs come first, then spare weapons equip waiting men. What is left pays for preparation | Agreed |
| Recruits | A few men join the War pool every month. Cards add more. Men are used up when they become fighting force | Agreed |
| New fighting force | Automatic: each month waiting men and spare weapons turn into reserve, limited by the scarcer one. This replaced the Training card | Agreed |
| Monthly losses | None. Fighting force is only lost in offensives. Attrition and disease may come later | Agreed |
| Front cap | Each side can have at most 100 on a front. The reserve has no cap | Agreed |
| Moving troops | Only through the Move Troops card, once every six months. The reserve doesn't feed the fronts on its own: it is where new troops wait to be sent somewhere | Agreed |
| Offensive size | Major multiplies both sides' losses by 2. Minor gives a mild bonus to your next offensive on that front, which doesn't stack | Agreed |
| Armaments shortage | Worse combat in attack and defence. It doesn't kill troops by itself | Agreed |
| Military funding | The new name for War investment: pay and upkeep apart from armaments. Compared with the army's needs, it gives a combat effect in steps: -20%, -10%, -5%, 0, +5% or +10%, in attack and defence. More than 10% over adds nothing. A shortage worse than 20% also raises dissent, as soldiers form councils or desert | Agreed |
| Enemy replenishment | A constant amount per front each month, up to the cap. It rises sharply in the West once American troops arrive | Agreed |
| Enemy offensives | Are events, with no advance warning. The historical ones are major, the later repeating ones minor | Agreed |
| Inventions | Gas, gas masks, tanks and stormtrooper tactics are each adopted once. Each raises combat effectiveness and monthly armaments needs, instead of costing stockpile | Agreed |
| Food | Shown as production and consumption, so later cards can change either one | Agreed |
| Home tab | First tab: dissent, when revolution is due at the current rate, and how manpower and investment are split | Agreed |
| Trenches | Both sides have them from the start, no card | Agreed |
| Combat | No randomness, so the preview matches the result | Agreed |
| West falls first | Remaining America and submarine events are cancelled | Proposed |
| Author credit | Mod by LowTierCog; base game by Autumn Chen | Agreed |
| First screen | Ludendorff's "we will make a hole" quote, then a short note that his 1918 spring offensives broke through several times and still lost the war | Agreed |

## Cards

"Step" means a fixed amount set in the tuning block. Default cooldown is 3 months. Every card can be returned to hand for free, or set aside, which discards it and uses the month.

### Home Front deck

| Card | Simulates | Effect | Source |
|---|---|---|---|
| Farm Labour | Sending men back to the fields | Move a step of manpower to Agriculture, from Armaments or War | Implied by brief |
| Farm Investment | Fertiliser and machinery | Move a step of investment to Agriculture, from Armaments or War | Implied by brief |
| Factory Labour | Assigning workers to war industry | Move a step of manpower to Armaments, from Agriculture or War | Implied by brief |
| Conscription | Widening the draft | More recruits every month. Dissent grows faster from then on | Brief, changed |
| Taxes | Paying for the war at home | Add investment to a sector of your choice. Dissent grows faster from then on | Brief |
| Recruitment Drive | Persuading men to enlist | Add manpower to War, in one of three ways: an appeal (small gain), cash incentives (costs investment), or aggressive recruitment (larger gain, raises dissent). Each way works three times | New |

### General Staff deck

| Card | Simulates | Effect | Available | Source |
|---|---|---|---|---|
| Munitions Contracts | State orders to industry | Move a step of investment to Armaments, from Agriculture or War | Start | Implied by brief |
| Army Allocation | Sending men to the army | Move a step of manpower to War, from Agriculture or Armaments | Start | Implied by brief |
| Military Funding | Soldiers' pay and upkeep | Move a step of investment to War, from Agriculture or Armaments. A better-funded army fights better | Start | New |
| Move Troops | Rail transfers between fronts | Move up to 30 fighting force between West, East and reserve. Arrives at once. 6-month cooldown, which setting the card aside also starts | Start | Replaces Prioritize a Front |
| Launch an Offensive | An attack on one front | Pick a front, see modifiers and losses, then launch a minor or major offensive. 6-month cooldown shared by both fronts, which setting the card aside also starts | Start | Brief |
| Artillery Preparation | Massing guns and shells | Spend stockpile. Your next offensive costs you less | Start | New |
| Fortify a Front | Deeper defensive lines | Spend stockpile. The next enemy offensive on that front does less damage to you | Start | New |
| Gas | Chemical weapons | One time. Defenders lose more to your offensives, until the enemy gets masks. The army needs more armaments | Spring 1915 | Brief |
| Gas Masks | Protecting your troops | One time. Cancels enemy gas. The army needs more armaments | Later in 1915 | Brief |
| Tanks | Building an armoured force | One time. Your offensives cost you less. The army needs more armaments | Autumn 1916 | Brief |
| Stormtrooper Tactics | Precise artillery, concentrated forces, and officers deciding on the spot | One time. Weakens enemy trenches in your offensives. The army needs more armaments | Autumn 1917 | New |
| Send Lenin to Russia | The sealed train | Russia is pushed out of the war. German dissent rises and fighting force falls | After revolution | Brief |

Held back until we have feedback: war bonds, rationing, grain from occupied territory.

## Phases

### 0. Setup
- [x] Create the `ww1-mvp` branch
- [x] Commit `scripts/` and `out/html/d3.v7.min.js` (fresh installs and the GitHub Pages build need them)
- [x] Commit the design doc and this plan

### 1. Clean base
- [x] Remove Weimar scenes, keeping the license and credits
- [x] Set the title (Totaler Krieg) and author credits in `source/info.dry`, `index.html` and `game.js` (a new title also separates our saves from the original's)
- [x] Replace the difficulty menu with a single Start
- [x] First screen with the Ludendorff quote and a stub for the note
- [x] Remove the German language option, which depends on the old tabs
- [x] The game builds, starts, and advances month by month

### 2. Economy and tabs
- [x] Training card (replaced by automatic training in phase 3)
- [x] Tuning block with every placeholder number
- [x] Monthly food, armaments, stockpile, reserve and dissent calculations
- [x] Home, Agriculture, Armaments and War tabs
- [x] Monthly report: what changed and why
- [x] Lose at 100 dissent

### 3. War
- [x] Automatic training, monthly recruits and front caps
- [x] Move Troops card, the only way to move troops
- [x] One combat calculation shared by both sides, driven by a modifier table
- [x] Military funding (in steps) and armaments shortage as combat modifiers, shown on the War tab
- [x] Dissent from badly underfunded troops
- [x] Launch an Offensive card: minor and major, preview and loss breakdown
- [x] Enemy replenishment
- [x] Scheduled enemy offensives as events, then one every six months
- [x] Win and lose conditions for both fronts

### 4. Cards
- [ ] Home Front deck (6), replacing the temporary card in `source/scenes/cards/`
- [ ] General Staff deck (the other 10), replacing the other temporary card
- [ ] Cooldowns, return to hand, and set aside
- [ ] Declining a weapon card never removes it for good

### 5. Events
- [ ] Submarine warfare, Wilson's demand (September 1915), the generals' request (February 1917)
- [ ] America joins: spring 1916, April 1917 or spring 1918. Western enemy replenishment rises once its troops arrive
- [ ] Russian Revolution, which cuts Russian replenishment and unlocks Lenin
- [ ] Weapon announcements, and enemy weapons arriving automatically
- [x] Remove the temporary event, `placeholder_event.scene.dry` (done in phase 3)

### 6. Balance
- [ ] Script that plays many full games with fixed strategies
- [ ] A passive player loses, and neither front falls on its own. True in phase 3 tests, so check it again once all the cards are in
- [ ] Offensive-only loses
- [ ] Neglecting food, armaments or the front each loses in its own way
- [ ] Balanced East-first and West-first can both win. West first is much stronger in the phase 3 tests
- [ ] Military funding is a real pressure, not a permanent bonus
- [ ] Western replenishment, looked at again once America and the phase 4 cards are in
- [ ] A wanted card usually takes a month or two to draw

### 7. Release
- [ ] Human-written text replaces every `TODO(text)` stub, including the opening and endings
- [ ] Full playthrough in a browser, including save and load
- [ ] Merge to `main` and publish

## Phase 3 test results

Run on 1 January 2027 with the placeholder numbers, before most cards exist. A script played full games through the real engine, 20 per strategy, with different card draws each time. Differences of a few wins are luck of the draw. These show the shape of the game, not its final balance.

### Strategies

| Strategy | What it does |
|---|---|
| Passive | Never attacks or moves troops |
| Reckless | Attacks as soon as the card is drawn, and never moves troops. Tried in the West and East, with only major offensives or minor then major |
| Planned | Reinforces a weak front first, then builds up its target front. Holds the Offensive card until the odds are acceptable, and moves to the other front when the first falls |

Planned comes in two versions. **Cautious** launches a major offensive only if it kills at least as many as it costs. **Bold** accepts killing 75% as many.

### Results with the current numbers

Trenches cost the attacker 30% more in the West and 10% more in the East. The enemy replenishes 3 a month in the West and 2 in the East.

| Strategy | Wins | How the other games ended |
|---|---|---|
| Passive | 0 | 20 East lost |
| Reckless, all four kinds | 0 | Always lost the front it attacked |
| Planned West first, bold | 10 | 10 revolutions |
| Planned West first, cautious | 11 | 9 revolutions |
| Planned East first, bold | 3 | 17 revolutions |
| Planned East first, cautious | 0 | 19 revolutions, 1 West lost |

Wins came between early 1919 and early 1920. Revolution comes in early 1920 if nothing changes dissent.

### Wins out of 20 with other numbers

Passive and reckless play lost every game in the trench and replenishment rows. They weren't run for the others.

| Changed | Value | West, bold | West, cautious | East, bold | East, cautious |
|---|---|---|---|---|---|
| Nothing | | 10 | 11 | 3 | 0 |
| Trenches, West / East | 50% / 20% | 19 | 1 | 5 | 0 |
| | 40% / 20% | 16 | 0 | 5 | 0 |
| | 30% / 20% | 16 | 11 | 0 | 0 |
| | 20% / 20% | 14 | 16 | 0 | 0 |
| | 20% / 10% | 12 | 16 | 1 | 0 |
| Enemy replenishment, West / East | 4 / 2 | 8 | 0 | 0 | 0 |
| | 4 / 3 | 0 | 0 | 0 | 0 |
| | 5 / 3 | 0 | 0 | 0 | 0 |
| | 3 / 1 | 20 | 20 | 20 | 14 |
| Russian replenishment stops in 1917 | | 20 | 20 | 0 | 14 |
| Enemy attacks East where it attacked West, and the reverse | | 0 | 0 | 18 | 2 |

### What we learned

- Passive and reckless play lose, and planning can win. That is the theme working.
- Trenches started at 50% / 20%. That was too strong: in the West, a major offensive at equal force cost Germany more than the enemy even with every bonus available in phase 3. At 30% / 10% an unprepared attack is still bad, but a prepared one pays off.
- West first is much stronger than East first, because five of the seven historical enemy offensives are in the West. Each one costs the enemy more than it costs Germany, so the West wears itself down. Swapping the fronts of those offensives reverses the result.
- Historically Russia collapsed from within, which the game doesn't have until phase 5. Having the revolution cut Russian replenishment should help. It may not be enough alone: bold East first beat Russia in every game where replenishment stopped in 1917, but never broke the West in time.
- Enemy replenishment matters most. Small changes decide whether a front can fall at all.
- Military funding is too easy. The three strategies measured had the full +10% bonus in 67% to 80% of months, because losses shrink the army while funding stays the same.
- An earlier version moved reserves to the fronts automatically. There, a passive player beat the West by 1917. Making Move Troops the only way to move troops fixed that.
