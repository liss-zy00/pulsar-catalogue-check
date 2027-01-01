# Pulsar catalogue check

**In version 2.9.0 of the ATNF Pulsar Catalogue, 42 pulsars have at least one wrong or missing value, and 64 pairs of entries look like the same pulsar listed twice: 58 are confirmed, 6 are probable. The largest group: 19 pulsars have the two components of their proper motion swapped.**

The [ATNF Pulsar Catalogue](https://www.atnf.csiro.au/research/pulsar/psrcat/) (4,503 pulsars) is the reference list used in almost every pulsar study. This project tests each entry against itself, then compares the suspicious ones with the paper they cite.

## Findings

Seen on 30 December 2026. Every row was compared with the cited paper.

**1. Proper motions swapped in 19 pulsars.** Values from McEwen et al. (2024, `msk+24`) have ecliptic longitude stored as latitude, and the reverse. Some entries also have a proper motion in right ascension and declination from another paper. Converted to ecliptic, they agree with the paper and not with the catalogue:

| Pulsar | Other papers, converted (lon, lat) | McEwen et al. (lon, lat) | Catalogue (lon, lat) |
|---|---|---|---|
| J0509+3801 | 2.4, −6.1 | 3.1, −7.0 | **−7.0, 3.1** |
| J1327+3423 | −9.3, −0.2 | −8.49, 1.44 | **1.44, −8.49** |
| J1434+7257 | 7.1, −5.3 | 7.31, −7.1 | **−7.1, 7.31** |
| J1641+8049 | 2.0, 0.0 | 1.5, −0.14 | **−0.14, 1.50** |

All in mas/yr. The total speed does not change, but the direction does. That matters for tracing a pulsar back to its birthplace.

**2. Wrong position in 5 pulsars.** The position contradicts the pulsar's own name.

| Pulsar | Catalogue | Paper |
|---|---|---|
| J1244-4708 | DECJ 47:08:01.9 | −47:08:01.9 |
| J1816-0518 | DECJ 05:18:02.0 | −05:18:02.0 |
| J0535-0231 | DECJ 02:31:50.196 | −02:31:50.196 |
| J0514-4002E | RAJ 05:28:14.737 | 05:14:06.737 |
| J1431-6328 | RAJ 14:13:21.23 | 14:31:21.23 |

**3. Other wrong or missing values**: orbital decay, Shapiro delay, orbital epochs, eccentricity, flux and pulse width. The full list is in [`results/errors.csv`](results/errors.csv).

**4. 64 pairs of entries look like the same pulsar listed twice.** That is 63 entries too many, 1.4 % of the catalogue. An older name with a rough position often stays in the list after a better measurement comes under a new name.

- We looked for pairs with the same period (within 0.1 %), the same dispersion measure and less than 1.5 degrees apart. There are 66. With the periods exchanged between pulsars, about 1 pair appears by chance, and never more than 4 in 300 tries. A second program finds the same 66.
- Each pair was then checked in the papers. **58 pairs are the same pulsar.** In some, the paper says so: [Sengar et al. 2023](https://arxiv.org/abs/2302.00255) say that J1537-61, J1851+10 and J1901+13 were also found by other surveys. In most, the same survey published a rough position first and the timed one later, and both entries stayed. In six, the two entries agree so well that they can only be one source: in J1954+4347 and J1954+4357, the slowdown in one predicts the frequency in the other.
- Six pairs are probably the same: the numbers agree, but no paper says it. Two of the 66, and one more from our first list, are doubtful.
- The reason and the paper for each pair are in [`results/possible_duplicates.csv`](results/possible_duplicates.csv).
- Our first version said 35 pairs. Many were missing.

**5. The period of J2215+4524 is wrong by exactly one turn per sidereal day.** This pulsar is in the catalogue twice, with two periods:

| Entry | Period (s) | Source | Spread of 183 pulses |
|---|---|---|---|
| J2215+45 | 2.7231360577 | [McKenna et al. 2024](https://arxiv.org/abs/2302.12661), LOFAR in Ireland | **2.5 ms** |
| J2215+4524 | 2.7230498235 | [Dong et al. 2023](https://arxiv.org/abs/2210.09172), CHIME | 101 ms |

- The two frequencies differ by 1.00000 turn per sidereal day. CHIME does not move: it sees each source once per sidereal day, so one extra turn between two visits is easy to miss. The CHIME team [warned of this in general](https://arxiv.org/abs/2012.02320) for its first pulsars.
- We tested both periods on the public pulse times of LOFAR. The LOFAR period fits. The pulses inside each session, without counting turns from one day to the next, also choose it: −0.005 ± 0.004 turns, where CHIME would be 1.
- A [catalogue from Pushchino](https://arxiv.org/abs/2612.36884) (December 2026) had already noted that this source is listed twice and that the periods disagree. We did not find the reason given anywhere.
- The same test gives no error for two other CHIME pulsars, J0209+5759 and J2355+1523.

**6. Three redback candidates that look like ordinary double stars.** Redbacks are pulsars with a small star as companion. These three come from lists of gamma-ray sources without an identified origin. Their light curves have two equal, sharp dips per orbit, 0.42 to 0.58 mag deep. In the five confirmed redbacks with two dips per orbit that we could measure in Gaia DR4, the change is never above 0.23 mag. Two touching stars that eclipse each other give exactly this shape.

![Three candidates and three confirmed pulsars](figures/redback_candidates.png)

| Candidate | Published orbit (h) | Our orbit (h) | Change in G (mag) |
|---|---|---|---|
| 4FGL J1701.8-2226 | 7.80 | 7.80 | 0.58 |
| 3FGL J2221.6+6507 | 3.96 ([COBIPULSE](https://arxiv.org/abs/2410.18199)) | **8.449** | 0.50 |
| 4FGL J0705.8-0004 | 7.49 | 7.49 | 0.42 |

Gaia DR4 already lists 3FGL J2221.6+6507 as an eclipsing pair with a period of 8.4487 h, and ZTF agrees. If the star is not the companion of a pulsar, the source of the gamma rays is still unknown. A spectrum of each star would settle it.

**7. A search for new companions in the southern sky found none.** We took 184 stars that match an X-ray source inside a gamma-ray source without an identified origin, in the part of the sky that the ZTF telescope cannot see. 128 have at least 20 visits in Gaia DR4. The four clear periods all belong to known stars: three eclipsing pairs and one RR Lyrae. Another 40 stars show a false period close to 2 h, which comes from the way Gaia scans the sky. Anyone using Gaia light curves to look for short orbits should reject periods from 1.95 to 2.06 h unless other data confirm them.

## Find what you need

| You want | Go to |
|---|---|
| Every error, with the paper's value and a link | [`results/errors.csv`](results/errors.csv) |
| The 19 swapped proper motions | [`results/swapped_proper_motions.csv`](results/swapped_proper_motions.csv) |
| Pairs that look like one pulsar, with the verdict, the reason and the paper for each | [`results/possible_duplicates.csv`](results/possible_duplicates.csv) |
| The redback candidates and the confirmed pulsars, side by side | [`results/redback_candidates.csv`](results/redback_candidates.csv) |
| The 184 southern stars and the verdict for each | [`results/southern_search.csv`](results/southern_search.csv) |
| Raw flags from the script | [`results/flags.csv`](results/flags.csv) |

## Reproduce

Download the catalogue package from the ATNF site, then:

```bash
python code/check.py psrcat.db
python code/duplicates.py psrcat.db          # needs numpy
python code/period_J2215.py J2215+45.tar     # needs numpy and astropy; data: zenodo.org/records/4438541
```

`check.py` needs only Python 3. It raises the main flags. A flag is not an error: large but correct values, such as the orbital decay of J1302-6350, are also flagged. The comparison with the papers was done separately.

## Limits

- Independent work, not peer reviewed. Not yet confirmed by the catalogue team.
- For pairs from one survey, "the same pulsar" means that the survey, the period, the dispersion measure and the area of sky agree. The papers do not always name the old entry.
- For J2215+4524 we did not have the pulse times of CHIME, only those of LOFAR.
- Some orbital decay values (−1.37, −10, 5.92, −2.3) may follow the habit of leaving out a power of ten. As plain numbers they are wrong.
- The redback comparison uses only five confirmed pulsars. A pulsar with an unusual companion is not excluded.
- The southern search can miss a companion that is faint or changes little: 56 of the 184 stars have too few visits, and 81 show no clear period.
- Errors that look plausible cannot be found this way, so the list is not complete.

## Cite and reuse

See [`CITATION.cff`](CITATION.cff). Please also cite the catalogue: Manchester et al. 2005, AJ 129, 1993. Code under the [MIT licence](LICENSE).
