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
| Which cards | The 17 below | Proposed |
| Difficulty modes | One mode: 3-card hand, cards can be returned to hand, saving on (the base game's Normal) | Agreed |
| Allocation | Manpower and investment move only through cards; tabs are read-only | Proposed |
| Stockpile | Surplus armaments are stored. They cover the army's needs if output falls short, equip men through Training, and pay for new weapons and preparation | Agreed |
| Recruits | Men assigned to War wait there until trained, and are used up when they become fighting force | Agreed |
| Training | Fighting force is created only by playing the Training card, never automatically. Each play is limited by the scarcer of men and weapons | Agreed |
| War investment | Is military funding: pay and upkeep not covered by armaments. It has no part in training. Funding is compared with the size of the army, and gives a combat bonus or penalty on both fronts, in attack and defence | Proposed |
| Food | Shown as production and consumption, so later cards can change either one | Agreed |
| Home tab | First tab: dissent, when revolution is due at the current rate, and how manpower and investment are split | Agreed |
| Trenches | Both sides have them from the start, no card | Proposed |
| Combat | No randomness, so the preview matches the result | Proposed |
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
| Conscription | Widening the draft | Add manpower to a sector of your choice. Dissent grows faster from then on | Brief |
| Taxes | Paying for the war at home | Add investment to a sector of your choice. Dissent grows faster from then on | Brief |
| Training | Drilling and equipping new units | Turn waiting men and stockpiled weapons into fighting force in the reserve. 1-month cooldown, so a bad draw doesn't cut off reinforcements for long | New |

### General Staff deck

| Card | Simulates | Effect | Available | Source |
|---|---|---|---|---|
| Munitions Contracts | State orders to industry | Move a step of investment to Armaments, from Agriculture or War | Start | Implied by brief |
| Army Allocation | Sending men to the army | Move a step of manpower to War, from Agriculture or Armaments | Start | Implied by brief |
| Military Funding | Soldiers' pay and upkeep | Move a step of investment to War, from Agriculture or Armaments. A better-funded army fights better | Start | New |
| Prioritize a Front | Rail transfers between fronts | Move priority one step: West first, balanced, East first | Start | Brief |
| Launch an Offensive | A major attack | Pick a front, see modifiers and losses, then commit. 6-month cooldown shared by both fronts | Start | Brief |
| Artillery Preparation | Massing guns and shells | Spend stockpile. Your next offensive costs you less | Start | New |
| Fortify a Front | Deeper defensive lines | Spend stockpile. The next enemy offensive on that front does less damage to you | Start | New |
| Gas | Chemical weapons | Spend stockpile. Defenders lose more to your offensives, until the enemy gets masks | Spring 1915 | Brief |
| Gas Masks | Protecting your troops | Spend stockpile. Cancels enemy gas | Later in 1915 | Brief |
| Tanks | Building an armoured force | Spend stockpile. Your offensives cost you less | Autumn 1916 | Brief |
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
- [x] Training card (moved up from phase 4, because the economy can't be tested without it)
- [x] Tuning block with every placeholder number
- [x] Monthly food, armaments, stockpile, reserve and dissent calculations
- [x] Home, Agriculture, Armaments and War tabs
- [x] Monthly report: what changed and why
- [x] Lose at 100 dissent

### 3. War
- [ ] Monthly attrition on both fronts
- [ ] Reserve and priority movement
- [ ] One combat calculation shared by both sides, driven by a modifier table
- [ ] Military funding as a combat modifier, shown on the War tab
- [ ] Offensive preview and loss breakdown
- [ ] Scheduled enemy offensives, then one every six months
- [ ] Win and lose conditions for both fronts

### 4. Cards
- [ ] Home Front deck (the other 5; Training is done in phase 2), replacing the two temporary cards in `source/scenes/cards/`
- [ ] General Staff deck (11)
- [ ] Cooldowns, return to hand, and set aside
- [ ] Declining a weapon card never removes it for good

### 5. Events
- [ ] Submarine warfare, Wilson's demand (September 1915), the generals' request (February 1917)
- [ ] America joins: spring 1916, April 1917 or spring 1918
- [ ] Russian Revolution, which unlocks Lenin
- [ ] Weapon announcements, and enemy weapons arriving automatically
- [ ] Remove the temporary event, `placeholder_event.scene.dry`

### 6. Balance
- [ ] Script that plays many full games with fixed strategies
- [ ] Well-played games are rarely lost only because Training didn't come up
- [ ] Offensive-only loses
- [ ] Neglecting food, armaments or the front each loses in its own way
- [ ] Balanced East-first and West-first can both win
- [ ] A wanted card usually takes a month or two to draw

### 7. Release
- [ ] Human-written text replaces every `TODO(text)` stub, including the opening and endings
- [ ] Full playthrough in a browser, including save and load
- [ ] Merge to `main` and publish
