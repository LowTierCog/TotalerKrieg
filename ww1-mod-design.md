# WW1 mod for Social Democracy: An Alternate History

This is a design brief for a minimum viable product. It describes what the game should feel like and how its parts relate. It leaves numbers, formulas and implementation open on purpose.

## The idea

You run Germany's war effort in WW1. You don't fight the battles. You keep the army supplied and the country fed for long enough to outlast the enemy.

The theme: **tactics alone cannot win a war. It takes a sensible strategy.** A player who only orders offensives should lose. A player who balances the home front and the war should have a chance.

The game opens just after the Battle of the Marne in 1914. The opening text explains that the war of movement has failed and a war of attrition has begun.

## How a turn works

Keep the base game's core loop. The player draws cards and acts on one, which moves the game forward one month. Then the month plays out: output, fighting, dissent and any events.

Cards the player doesn't use stay in their hand, and the hand has a limit. The main source of tension is planning around the draw: getting the right cards, in the right order, before the situation changes.

## The three tabs

The sidebar has three tabs: **Agriculture, Armaments and War**.

**Manpower** and **investment** are shared between all three. Giving more to one means less for the others.

### Agriculture

- Output depends on manpower and investment.
- If output falls below what the country consumes, home dissent rises. The bigger the gap, the faster it rises.
- Germany could not fully feed itself, so output can never quite meet demand. Dissent always rises at least a little. Good management keeps the gap small, and taking too many men off the farms widens it.
- The **Entente blockade** reduces output throughout the war.

### Armaments

- Output depends on manpower and investment.
- If output and the stockpile fall below what the army consumes, Germany fights worse in attack and defence. The bigger the gap, the bigger the penalty.

### War

- Shows German and enemy fighting force on each front, Germany's reserve, and German home dissent.
- Manpower here waits in a stockpile, and some recruits join it every month. Waiting men and spare armaments automatically become new fighting force, which goes into the reserve first.
- Investment here is **military funding**: pay and other costs outside armaments. Being above or below the army's needs gives a combat bonus or penalty in steps, from -20% to +10%. Going more than 10% over adds nothing, because morale is already high. A shortage worse than 20% also raises home dissent, as soldiers form councils or abandon their posts.

**Fighting force** is shown as a number for each side on each front. It is a single value that stands in for army size, morale and troop quality, which the MVP does not track separately.

## The fronts

There are two fronts, **West** (France and Britain) and **East** (Russia). Each enemy has its own fighting force. Germany's is split into three pools: **West, East and Reserve**.

Each side can have at most 100 fighting force on a front, and the reserve has no limit. Fighting force is only lost when someone launches an offensive. Once both sides are at the cap, winning means replenishing faster than the enemy does. The enemy gains a constant amount on each front every month. The player shapes the war through two cards:

- **Launch an offensive:** attack on one front. It can be played once every six months, and that limit is shared between fronts. Attacking in the East means not attacking in the West. Setting the card aside also uses up the six months.
  - A **major** offensive doubles the losses on both sides, so it suits a temporary edge.
  - A **minor** offensive finds weak points, a mild bonus to the next offensive on that front.
- **Move troops:** move an amount of fighting force between West, East and reserve. It can be played once every six months, so the player has to be deliberate about which front to reinforce.

### The reserve

The reserve is where new troops wait before they are sent somewhere. It doesn't fight or take losses.

- **What goes in:** new fighting force from conscription and armaments, and the troops freed when an enemy front collapses.
- **What comes out:** only what the player sends to a front with the Move Troops card. Nothing moves on its own.

Because troops can only be moved every six months, the player has to plan ahead and build up a front before launching an offensive there. Building up one front leaves the other thinner when the enemy attacks.

### How an offensive resolves

Every offensive, German or enemy, triggers the same combat calculation. It starts from the fighting force on each side, applies the modifiers in play, and inflicts losses on both the attacker and the defender. Losses scale with the size of the opposing force.

| Modifier | Effect |
|---|---|
| Trenches | Attacker loses more |
| Tanks | Attacker loses less |
| Gas | Defender loses more |
| Gas masks | Cancel the effect of gas |
| Stormtrooper tactics | Weaken the defender's trenches |
| Weak points identified | Defender loses more |
| Armaments shortage | Germany loses more and inflicts less, in attack and defence |
| Military funding | Germany fights better or worse, in attack and defence |

Guidelines:

- Modifiers should be easy to add, remove and adjust. This table is a starting set.
- Trenches are much stronger in the West than in the East. Western offensives should cost both sides roughly equally, while a well-prepared Eastern offensive can cost the enemy clearly more.
- The player should see which modifiers apply before committing, and a breakdown of the losses afterwards.
- Preparing first, by drawing and playing the right cards, is what turns a bad offensive into a good one.

### New weapons

Weapons become available on roughly their historical dates. The dates are the same every game, so a player can save resources for a weapon they know is coming.

| Weapon | Available from |
|---|---|
| Trenches | Start of the game |
| Gas | Spring 1915 |
| Gas masks | Later in 1915 |
| Tanks | Autumn 1916 |
| Stormtrooper tactics (Germany only) | Autumn 1917 |

Once a weapon is available, Germany adopts it by playing a card, once. It makes the army more effective and raises its monthly armaments needs. The enemy gets weapons automatically.

Stormtrooper tactics stand for what generals worked out near the end of the war: precise artillery, concentrated forces, and officers making decisions instead of following rigid plans.

Gas is strongest in the short window before masks arrive.

### Enemy offensives

The enemy attacks on set dates that mirror historical battles. Each one is an event, with no warning beforehand:

| Date | Front | Offensive |
|---|---|---|
| Autumn 1915 | West | Champagne and Artois |
| Summer 1916 | East | Brusilov |
| Summer 1916 | West | Somme |
| Spring 1917 | West | Arras and Nivelle |
| Summer 1917 | East | Kerensky |
| Summer 1917 | West | Passchendaele |
| Summer 1918 | West | Hundred Days |

- If Russia has left the war, its remaining offensives don't happen.
- The war doesn't stop in November 1918. If it runs past the historical battles, the enemy launches an offensive every six months until one side breaks.

## Raising more resources

- **Conscription** brings in more recruits every month.
- **Recruitment drives** add manpower in one of three ways: an appeal, cash incentives that cost investment, or aggressive recruitment that gets more men but raises dissent. Each way works three times.
- **Taxes** add investment.

Conscription and taxes make home dissent grow faster from then on. They solve today's shortage by making the long war harder to survive.

## Special card

- **Send Lenin to Russia:** available once revolution begins in Russia. It pushes Russia out of the war, but raises German dissent and lowers German fighting force as the Bolsheviks inspire soldiers and workers.

## Key events

### Submarine warfare and America

Submarine warfare is decided through events, not cards. While it is active, it slowly chips away at the enemy's fighting force in the West every month. It begins in early 1915, as it did historically.

**September 1915: Wilson demands an end to submarine warfare.**

- **Refuse:** submarine warfare continues, and America joins in spring 1916, a year earlier than in our timeline.
- **Accept:** submarine warfare stops, and its benefit ends.

**February 1917: the generals ask to resume submarine warfare.** This only happens if the player accepted Wilson's demand.

- **Resume:** the benefit returns, and America joins in April 1917, the historical date.
- **Refuse:** America stays out for another year and joins in spring 1918.

When America joins, the enemy's replenishment in the West rises sharply once its troops reach Europe.

### Revolution in Russia

Revolution can happen only when both of these are true:

- It is early 1917 or later.
- Germany is winning in the East by a wide margin.

If Germany isn't far enough ahead by then, the revolution is delayed until it is. Revolution slows Russia's replenishment and makes the Lenin card available.

## Winning and losing

- **Win:** the enemy is defeated on both fronts.
- **Lose:** Germany's fighting force reaches zero on either front while that front is still open.
- **Lose:** German home dissent reaches 100 and revolution breaks out.

## Not in the MVP

- Monthly losses from attrition and disease
- Separate tracking of morale, troop quality and army size
- Enemy home dissent
- Individual trackers for Austria-Hungary, the Ottomans, Italy or other countries
- A map, unit movement or battles the player controls

## What good looks like

- The player always has several things they want to do, and has to hope the right cards come up. A full hand without the card they need can set a plan back a month or two while they play cards to make room.
- Order matters. A player planning an offensive wants to draw and play the cards that prepare equipment and soldiers first, then the offensive itself.
- When the cards don't cooperate, the player faces a real choice: wait and prepare, or act now and accept the risk.
- The player can see why dissent or fighting force changed.
- Neglecting food, armaments or the front each leads to a recognizable kind of defeat.
- East first and West first both feel like real strategies.

## Where to start

Look at how the fork already handles cards, decks, sidebar tabs, monthly turns and events, and reuse those patterns. Then propose a short plan before building. Use simple placeholder numbers that are easy to change, because balancing comes later.
