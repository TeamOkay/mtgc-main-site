## Overview

Rail Rush is a battle to control the most stations on a city's transit map. Teams earn coins from challenges around the city, then spend them at stations to claim and defend them. When the game ends, the team holding the most stations wins.

## Setup

The host creates the game, chooses the map (a city's transit network) and loads the challenges. Players then join a team. A game can accommodate two or three teams.

- **Teams.** Pick a team before the game starts. Once it starts, teams are locked.
- **Coins.** Each team has one shared coin balance, visible to every teammate. The host decides how many coins each team starts with and can add or remove coins during the game.
- **Phones.** The site is the shared scoreboard. Everything below (placing coins, completing challenges) is recorded there as it happens.

## Claiming stations

Every station starts neutral. To claim one, tap it on the map and add coins. The coins leave your balance for good: they are never refunded, even if the station is later taken from you.

A station shows who leads it and by how many coins. The lead can never be more than 5.

- **Neutral station.** You can place up to 5 coins. You now lead by that many.
- **Your station.** Add coins to raise your lead, up to 5.
- **A rival's station.** Your coins first cancel their lead. If you place exactly their lead, the station goes neutral. Place more and you lead by the difference. To take over a station a rival leads by 3, you can place at most 8 (3 to cancel, 5 for your own lead).
- **Three teams.** Coins from any other team count against the leader's lead in the same way.

The site fills in a default amount: one more than the current leader's lead when a rival leads, enough to take the station. It never lets you place more than you can use or afford.

| Station now | You place | Result |
| --- | --- | --- |
| Neutral | 5 | You lead by 5 |
| You lead by 2 | 3 | You lead by 5 |
| Rival leads by 3 | 3 | Neutral |
| Rival leads by 3 | 6 | You lead by 3 |

## Challenges

Challenges are how teams earn coins. Each one has a description, a reward, a type and a location on the map: a specific station, a random station on a named line, or a random station anywhere.

**When they appear.** A few challenges are live when the game starts (3 by default). Every time one is completed or closed, two more appear. The host can cap how many are live at once (10 by default) and can make challenges expire and be replaced after a set time.

**Doing one.** Go to the challenge's station, do the challenge, then input whether you Completed or Failed on the site. The first team to complete a challenge wins its reward, and the challenge closes for everyone.

**Failing.** A team that fails earns nothing and cannot try that challenge again. For each team that fails it, the reward for the others is multiplied by 1.5. If every team fails, the challenge is removed.

**Types.**

| Type | Reward |
| --- | --- |
| Standard | A fixed number of coins |
| Steal | A percentage of each rival's coins, taken from them (never more than 100%) |
| Variable | Coins per unit. Before you attempt it, call your number; the reward is your number times the per-unit reward |
| Multiplier | A percentage of your own coins, added to your balance |

Rewards are rounded to whole coins after any failure bonus.

## Get here!

If the host turns it on before the game starts, one station is marked as Get here! and carries a bonus (20 coins by default). The first team to reach it and press Completed gets the coins. The mark then moves to a new station, and the next one avoids the line the previous one was on whenever it can.

## Ending the game and winning

The game ends when the host ends it, when the time limit the host set runs out (a countdown shows in the header). The site will automatically end a game after 7 days with no activity.

The team controlling the most stations wins. Ties are broken in this order:

1. Most coins sitting on the stations a team leads (the sum of its leads).
2. Most coins left in the team's balance.
3. If still level, the game is a draw.

## Fair play and travel

The site does not track where anyone is, so these rules run on trust. They generally follow the television game this one is based on, *Jet Lag: The Game*, Season 17 (Taiwan: Rail Rush).

- **Be there.** Place coins at a station only while your team is physically at that station. The host should clarify whether challenges may be completed only after visiting a station, or whether they just must be completed in the station's vicinity.
- **Travel.** Travel is free, but you may pass through only stations your team controls. To pass through a neutral or rival station, place enough coins there to lead it. A team with no coins can travel only through its own stations, unless the host has turned on debt (below).
- **Honest reporting.** Press Complete or Fail truthfully. If something is recorded wrongly, tell the host, who can adjust coin balances or reset stations.

## Debt (optional rule)

The host can turn debt on before the game starts; it cannot be changed once the game is running. It lets a team pass through a station it cannot afford to lead.

The price to lead a station is 1 if it is neutral, or the leader's lead plus 1 if a rival holds it. With debt on, a team whose balance is below that price may pass through anyway, by pressing Pass through on debt on the station:

1. All of the team's coins (up to the station's lead) go into the station, as if it had placed them. A rival's lead drops by that many.
2. The team then owes the lead that is left, plus 1. The debt comes out of its balance, which can go below zero.
3. The team that leads the station is paid the lead that is left. The extra 1 goes to nobody. At a neutral station the whole 1 goes to nobody.

Passing through a station your own team leads is free. A team that can afford the price places coins as normal. Each time a team passes through, it pays again.

While its balance is zero or below, a team cannot place coins. Challenge rewards add to the balance as normal, so a team can earn its way back. Steal and Multiplier challenges give nothing from a balance that is below zero.

| Station | Team has | Goes into station | Owes | Balance after |
| --- | --- | --- | --- | --- |
| Neutral | 0 | 0 | 1 | -1 |
| Rival leads by 5 | 0 | 0 | 6 (5 to the rival) | -6 |
| Rival leads by 5 | 2 | 2 (lead drops to 3) | 4 (3 to the rival) | -4 |
| Rival leads by 2 | 2 | 2 (station goes neutral) | 1 | -1 |

## Joining late, watching and sharing

- **Joining a running game.** Anyone with the game's password can still join after it starts, but only as a spectator. The host can then add them to a team.
- **Watching.** Spectators see the map, balances and the log, but cannot place coins or complete challenges.
- **After the game.** The result is saved to Past Games for everyone who played. Use Share results to copy a short or full summary with a link that anyone can open to view the finished game.
