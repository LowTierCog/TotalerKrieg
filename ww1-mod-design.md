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
- If output falls below what the country needs, home dissent grows rapidly.

### Armaments

- Output depends on manpower and investment.
- If output falls below what the army needs, fighting ability falls rapidly.

### War

- Shows German and enemy fighting ability on each front, and German home dissent.
- Manpower and investment here sustain Germany's fighting ability.

**Fighting ability** is a single abstract value. It stands in for army size, morale and troop quality, which the MVP does not track separately.

## The fronts

There are two fronts, **West** (France and Britain) and **East** (Russia). Germany's fighting ability is split between them, and each enemy has its own.

Every month, both sides on each front wear each other down automatically. The player shapes this only through cards:

- **Order a stance:** tell the generals on one front how to fight, such as defensively or aggressively.
- **Major offensive:** commit to a big push on one front. It hurts the enemy more, but costs more men and armaments.
- **Prioritize a front:** shift strength between East and West.

An offensive without enough armaments behind it should go badly.

## Raising more resources

- **Conscription** adds manpower.
- **Taxes** add investment.

Both make home dissent grow faster from then on. They solve today's shortage by making the long war harder to survive.

## Special cards

- **Unrestricted submarine warfare:** weakens France and Britain, but brings America into the war sooner.
- **Send Lenin to Russia:** available once revolution begins in Russia. It pushes Russia out of the war, but raises German dissent and lowers German fighting ability as the Bolsheviks inspire soldiers and workers.

## Key events

- **Revolution in Russia**, which opens the way to closing the Eastern front.
- **America joins the war**, which strengthens the enemy in the West.

## Winning and losing

- **Win:** the enemy's fighting ability is destroyed.
- **Lose:** Germany's fighting ability reaches zero.
- **Lose:** German home dissent reaches 100 and revolution breaks out.

## Not in the MVP

- Separate tracking of morale, troop quality and army size
- Enemy home dissent
- Individual trackers for Austria-Hungary, the Ottomans, Italy or other countries
- A map, unit movement or battles the player controls

## What good looks like

- The player always has several things they want to do, and has to hope the right cards come up. A full hand without the card they need can set a plan back a month or two while they play cards to make room.
- Order matters. A player planning an offensive wants to draw and play the cards that prepare equipment and soldiers first, then the offensive itself.
- When the cards don't cooperate, the player faces a real choice: wait and prepare, or act now and accept the risk.
- The player can see why dissent or fighting ability changed.
- Neglecting food, armaments or the front each leads to a recognizable kind of defeat.
- East first and West first both feel like real strategies.

## Still undecided

Ask before settling these:

1. Does America join eventually no matter what, or only because of submarine warfare?
2. What happens if neither side has broken by late 1918?
3. When one front closes, does all of Germany's strength there move to the other?

## Where to start

Look at how the fork already handles cards, decks, sidebar tabs, monthly turns and events, and reuse those patterns. Then propose a short plan before building. Use simple placeholder numbers that are easy to change, because balancing comes later.
