# Grow Child Grow (Childverse)

**A young person's idea to protect children from sexual exploitation online, with the proof behind it.**

<img src="icons/seedling.svg" alt="A small plant in a pot" height="110"> &nbsp; <img src="icons/two-children.svg" alt="An older child beside a younger child" height="110"> &nbsp; <img src="icons/three-layers.svg" alt="Three layers of safety around a child" height="110">

Childverse is a safer internet where children can play, learn and get help quickly. The first step is called **First Friend**. Children practise speaking up for a younger child for two minutes a day, so that they can also speak up for themselves.

I made it for the [UN Third Youth Human Rights Challenge](https://www.ohchr.org/en/special-procedures/sr-sale-of-children/third-youth-human-rights-challenge). It has not been tested with children yet.

## How it follows the aims of the Challenge

| What the Challenge wants | What this project does | See |
|---|---|---|
| Young voices and leadership | In the plan, people aged 18 to 26 lead the work. Two design ideas came from people aged 20 and 21 | [data/claims.csv](data/claims.csv) |
| Practical new solutions | One small first step, a six-month trial plan and a cost for each child | [data/cost.csv](data/cost.csv), [data/pilot.csv](data/pilot.csv) |
| Children taking part | In the plan, a council aged 12 to 17 can send back harmful rules | [icons/round-table.svg](icons/round-table.svg) |
| Useful for discussion, from local to global | Data from 21 countries. Anyone can change the tables and run the code again | [data/](data/), [run.py](run.py) |
| Commitment and new ideas | The design was attacked on paper, and its weak points are written openly | [docs/METHODS.md](docs/METHODS.md), [docs/LIMITS.md](docs/LIMITS.md) |
| A link with the Special Rapporteur's work | It answers the 2026 report A/HRC/61/45, which asks for prevention, trained adults and digital lessons | [data/sources.csv](data/sources.csv) |

## What the numbers say

| Result | Value |
|---|---|
| Children affected in one year, 21 countries | 20.3 million |
| Told no one | 41 out of 100 |
| Offender was someone the child knew | 57 out of 100 |
| Digital safety, share of 13 things a child needs | 4.8 in 100, range 1 to 11 |
| Cost for each child, each year | $9 to $21, my estimate |

<img src="results/donut.svg" alt="Donut chart of 13 things a child needs. Digital safety is 4.8 in 100" width="560">

Read [docs/LIMITS.md](docs/LIMITS.md) before you use any of these numbers.

## What is inside

- **Data**: tables on child needs, online abuse, risk by app, and cost
- **Proof**: 125 claims from my entry, linked to 70 sources
- **Statistical analysis**: logit means, Monte Carlo and bootstrap ranges, crimes divided by users, and a geometric mean risk score for 6 apps
- **Formulas**: 16 formulas, with the meaning of every letter
- **Code**: a small Python program that makes the numbers and charts again
- **Icons**: 17 drawings made for this project
- **Limits**: what is weak or still uncertain

## Run it

You need Python 3.10 or newer.

```
pip install -r requirements.txt
python run.py
python -m unittest
```

The first command installs numpy. The second makes all numbers and charts again and saves them in `results/`. The third checks the formulas, and checks that the numbers printed in the entry match the code.

## Find what you need

| You want to know | Open |
|---|---|
| Where one number came from | [data/claims.csv](data/claims.csv) |
| The link to a report | [data/sources.csv](data/sources.csv) |
| Which formula I used and why | [docs/METHODS.md](docs/METHODS.md) |
| What is weak or uncertain | [docs/LIMITS.md](docs/LIMITS.md) |
| How the icons were made | [docs/ICONS.md](docs/ICONS.md) |
| How the code saves carbon | [docs/GREEN.md](docs/GREEN.md) |
| Which standards I followed | [docs/STANDARDS.md](docs/STANDARDS.md) |

## Four kinds of claim

Each row in `claims.csv` has one of these words:

- **source**: the number is in a published report. I did not change it.
- **calculated**: I worked it out from published numbers.
- **estimate**: it depends on my own assumptions.
- **experience**: I or someone I asked saw this happen. It is not research.

## Privacy

There is no data about any single child here, only totals from published reports. Five people answered a question for this project. Their names and messages are not in this folder.

## Licence

The code is under the MIT licence. The text, icons and my own tables are under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The numbers taken from reports belong to their publishers, so please cite them too.

Ashutosh Shri Mishra, Lucknow, India
