<a className="gh-badge" href="https://datahub.io/core/corruption-perceptions-index"><img src="https://badgen.net/badge/icon/View%20on%20datahub.io/orange?icon=https://datahub.io/datahub-cube-badge-icon.svg&label&scale=1.25" alt="badge" /></a>

The US, UK and France scored their lowest Corruption Perceptions Index since 2012 in 2025, and two-thirds of countries score below 50. Scores for about 180 countries every year since 2012 on Transparency International's 0-100 scale, with the 1995-2017 scores kept apart.

The index ranks countries and territories by how corrupt their public sector is perceived to be by experts and business people, combining 13 independent assessments. This is a frozen snapshot of the 2025 edition, published on 10 February 2026 (see Upkeep).

## What stands out

- **Long-standing democracies are slipping.** The United States scored 64 in 2025, against 76 in 2015; the UK 70, against 82 in 2017; France 66. All three were at their lowest since the current method began in 2012.
- **The average is edging down.** The average score fell to a low of 42.5 in 2025, from 43 in 2012; about two-thirds of countries score below 50 in both years.
- **The top and the bottom.** Denmark (89), Finland (88) and Singapore (84) led in 2025; Somalia and South Sudan (9) and Venezuela (10) came last. Turkey fell furthest since 2012, from 49 to 31.

## Data

### data/cpi-2012-2025.csv

One row per country and year, 2012-2025 (2,494 rows, 183 countries and territories): name, ISO3 code, region, score (0-100), rank, standard error, number of sources and the 90% confidence interval, exactly as in Transparency International's results workbook. Each country carries the latest name TI uses for it.

### data/cpi.csv

The earlier file, for the years before 2012: one row per country or territory with a column for each year 1995-2017, on a 0-10 scale (2012-2017 values divided by 10). A blank means it was not covered that year.

It was tidied on 26 December 2026. Countries that appeared under several spellings (Côte d'Ivoire had seven) now have one row each, which took the file from 252 rows to about 190; years without a score, until then 0.0, are blank; the 2017 world average is gone from among the countries; and the 1995 scores of Pakistan, China and Indonesia, which were missing, were added from Transparency International's 1995 press release. Belgium and Luxembourg shared a score in 1995, and Serbia and Montenegro in 2003 to 2005, so those have rows of their own, as does Yugoslavia.

Scores are as first published (the 2011 ones unrounded). Transparency International later revised 11 of the 2015 scores, among them Mexico (35, now 31) and the Netherlands (87, now 84); the 2012-2025 file has the revised ones.

## Caveats

- **Compare only from 2012.** Transparency International changed its method in 2012 and says only scores from 2012 on can be compared over time. Do not join the two files into one series.
- **Small changes are noise.** A move of a point or two is usually within the confidence interval; TI flags only statistically significant changes.
- **Perceptions, not measured corruption.** Scores reflect expert and business assessments of public-sector corruption.

## Source and licence

Source: Transparency International, Corruption Perceptions Index 2025 results workbook (https://images.transparencycdn.org/images/CPI2025_Results.xlsx, sheet "CPI Historical"), retrieved 19 December 2026 and saved in `archiv/`; see https://www.transparency.org/en/cpi/2025. The 1995-2017 file was built earlier from TI's annual releases (`script/corruption-perceptions-index-dataflows.py`) and then tidied by hand, so running that script again would undo the changes above.

Licence: Transparency International states: "Except where otherwise noted, this work is licensed under CC BY-ND 4.0 © Transparency International 2026. Some rights reserved." The 2012-2025 values are reproduced unchanged. Please credit Transparency International.

## Upkeep

Frozen snapshot of the 2025 edition. TI publishes a new edition each February; to update, download the new results workbook into `archiv/`, point `script/build_2012_2025.py` at it and update the figures quoted here.
