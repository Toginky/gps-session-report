# GPS session report

**One page that tells a coach who worked, who didn't, and who still needs a fast run this week.**

![A one-page session report with a player table and drill charts](report.png)

## What it helps staff decide

- **Who needs top-speed work.** Each player is compared with their own best, so a front rower gets a fair go against a winger.
- **Which drill was really the hardest.** The hardest minute and repeat-effort bouts often point to a different drill than total distance does.
- **What to change next session.** The headline says how many players missed their speed target.

## How it works

1. `simulate.py` makes a session of 10 Hz speed data for 18 players and five drills.
2. `metrics.py` works out distance, high-speed distance, accelerations, the hardest minute and repeat-effort bouts.
3. `report.py` lays it out as a print-ready A4 page.

A repeat-effort bout is three or more hard efforts with under 21 seconds between them. A sprint is anything over 85% of the player's own best for a second or more.

## Run it

```
pip install -r requirements.txt
python report.py
python -m pytest
```

## Data

Every player and number here is made up by the code in this repo.

More projects: [live portfolio](https://toginky.github.io/sports-science-portfolio/)

<sub>Directed by Kit, built with AI coding tools.</sub>
