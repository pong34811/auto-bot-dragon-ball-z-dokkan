---
name: dokkan-teams
description: Dokkan team-building system, stage-winning rules, and per-team reference.
version: 0.2.0
---

# Dokkan Team-Building System & Account Teams

## How to Build a Winning Team

1. **Leader Skill First (Most Important)**
   - Check each teammate against the Leader Skill's listed **Category** and/or **Type**. Units not covered receive no leader-skill bonus; that can make a hard stage unsafe, but it does not by itself prove a defeat.
   - When mixing Categories, use a leader with an **All Types fallback** such as `LR SUPER PHY Goku` (`"Saiyan Saga" Ki +4, HP/ATK/DEF +130%` OR `All Types Ki +3, +70%`).
2. **Friend Supporter Synergy**
   - Pick a Friend Supporter whose Leader Skill also covers your team (same Category or All Types). On hard stages (Dokkan Events, SUPER, EZA, Challenge), never blindly pick row 1 if its leader skill does not match.
3. **Rotations & Slot Roles**
   - **Slot 1 (Tank):** Place a unit with high pre-attack DEF, guard, or damage reduction to absorb hits before attacking.
   - **Slot 2 (Main Attacker / Link Bridge):** Links with both Slot 1 and Slot 3; prioritizes 12+ Ki (18+ Ki for LRs) Super Attacks.
   - **Slot 3 (Floater / Support):** Rotates every 3 turns; ideal for Ki/DEF supports (`Krillin`, `Chiaotzu`) or Super Attack sealers (`Piccolo & Gohan`).
4. **Link Skills & Ki Management**
   - Matching Link Skills between adjacent units grant extra Ki, ATK, and DEF.
   - Aim for **12 Ki** on URs and **18 Ki** on LRs when possible.
5. **Type Advantage & Boss Mechanics**
   - Wheel: `AGL > STR > PHY > INT > TEQ > AGL` (Super vs Extreme also affects damage).
   - Check stage **Category Restrictions** and **Drop Rate Bonuses**. The `Low-Class Warrior` restriction reported for *Vanguard of the Space Pirate* is not visible in the saved difficulty screenshot; verify the live prompt before changing teams.
6. **Card Readiness**
   - A newly awakened LR/UR resets to **Lv 1** with weak stats. Train with Turtle School items before deploying on hard stages.

## Type-counter rule (every stage, user order 2026-12-26)

Before `Start!`, pick the team that beats the enemy type. A clear with the wrong team is still a clear, but write the enemy type down so the next run is right.

**1. Find the enemy type.** Look it up in the stage type log below, else in `Stage Details` on the prep screen, else read the coloured type icon beside the enemy portrait at the top of the first battle capture. The last boss decides when types are mixed.

**2. Choose the lineup.** LR PHY Goku stays leader (his "all Types +70%" covers everyone).

| Enemy | Attackers to bring | Leave out (weak to it) | Fillers |
|---|---|---|---|
| STR | AGL: Piccolo & Gohan, Vegeta + Nappa, SS2 Vegeta, Borgos | PHY: Chiaotzu, Shugesh | Krillin, Tien |
| PHY | STR: SSG Vegeta LR, Bardock | INT: Krillin, Fasha, Frieza | Piccolo & Gohan, Tien |
| INT | PHY: Chiaotzu, Shugesh (Goku already leads) | TEQ: Tien, Tora, Cell | SSG Vegeta LR, Piccolo & Gohan |
| TEQ | INT: Krillin, Fasha, Frieza | AGL: Piccolo & Gohan, Borgos, Vegeta + Nappa | SSG Vegeta LR, Chiaotzu |
| AGL | TEQ: Tien, Tora, Cell | STR: SSG Vegeta LR, Bardock | Krillin, Chiaotzu |
| Mixed / unknown | Team 3 (hard) or Team 2 (story) | - | - |

- Bring at least two attackers of the winning type and keep Lv 120+ cards only. Newer LRs (Bardock STR, Tien INT, Team Bardock INT, Cell TEQ, Wheelo AGL, Trunks AGL) may replace a UR of the same type when the live level is 120 or more.
- The same character cannot be in one team twice. If the game refuses a pick, take the next one in the row.
- Put the two strongest counters in slots 1-2 or 3-4 so they attack together (rotation notes: [BATTLE_IMPROVEMENTS](../dokkan-stages/BATTLE_IMPROVEMENTS.md)).
- Category limits come first: Vanguard needs Team 5, some Prime Battle stage 4s only accept that event's characters.
- **Friend:** pick a leader skill that covers the team, `All Types` or `Saiyan Saga`, not blindly the first row.
- **Medal or card farming:** open `Effect` on the prep screen. It names the bonus category; each 100% is one guaranteed extra drop. Once the stage is an easy win, bonus characters come before type.
- **Where to build:** slot 4 only. Teams 1, 2, 3 and 5 stay as they are. Take a capture of slot 4 before and after each change.

### Stage type log

| Stage | Enemy type (last boss) | Team used | Result | Evidence |
|---|---|---|---|---|

Add one row per stage, from a capture only.

## Account Teams (Team 5 verified 2026-12-26, others controller-reported 2026-12-16)

Lineups came from antigravity's live scan. No current Team List screenshot is archived, so they are not independently screenshot-verified. After the later Story run, antigravity reported selecting Team 2; the HOME image confirms LR PHY Goku as leader but does not distinguish Team 2 from Team 3.

| Slot | Status | Leader | Cost | Links | Notes | File |
|---|---|---|---|---|---|---|
| Team 1 | Configured | `LR INT SS Vegeta` Lv58 | 350 | 11 | **Leader mismatch:** 5/6 units get 0% buff | [team-1](teams/team-1.md) |
| Team 2 | Selected (controller-reported) | `LR PHY Goku` Lv150 | 269 | 9 | Full `"Saiyan Saga"` 130% team | [team-2](teams/team-2.md) |
| Team 3 | Ready | `LR PHY Goku` Lv150 | 288 | 10 | Strongest hybrid team (`LR STR SSG Vegeta` Lv150) | [team-3](teams/team-3.md) |
| Team 4 | Counter slot | `LR PHY Goku` | — | — | Rebuilt per stage; read it live first | [team-4](teams/team-4.md) |
| Team 5 | Ready | `LR PHY Goku` Lv150 | 219 | 7 | Goku + Team Bardock (Vanguard) | [team-5](teams/team-5.md) |
