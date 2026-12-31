# Pulsar catalogue check

**In version 2.9.0 of the ATNF Pulsar Catalogue, 41 pulsars have at least one wrong or missing value. The largest group: 19 pulsars have the two components of their proper motion swapped.**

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

**4. 35 pairs of entries may be the same pulsar listed twice**, for example J0146+3055 and J0146+31. These come from matching period, dispersion measure and position. They were not checked one by one.

**5. Three redback candidates that look like ordinary double stars.** Redbacks are pulsars with a small star as companion. These three come from lists of gamma-ray sources without an identified origin. Their light curves have two equal, sharp dips per orbit, 0.42 to 0.58 mag deep. In the five confirmed redbacks with two dips per orbit that we could measure in Gaia DR4, the change is never above 0.23 mag. Two touching stars that eclipse each other give exactly this shape.

![Three candidates and three confirmed pulsars](figures/redback_candidates.png)

| Candidate | Published orbit (h) | Our orbit (h) | Change in G (mag) |
|---|---|---|---|
| 4FGL J1701.8-2226 | 7.80 | 7.80 | 0.58 |
| 3FGL J2221.6+6507 | 3.96 ([COBIPULSE](https://arxiv.org/abs/2410.18199)) | **8.449** | 0.50 |
| 4FGL J0705.8-0004 | 7.49 | 7.49 | 0.42 |

Gaia DR4 already lists 3FGL J2221.6+6507 as an eclipsing pair with a period of 8.4487 h, and ZTF agrees. If the star is not the companion of a pulsar, the source of the gamma rays is still unknown. A spectrum of each star would settle it.

**6. A search for new companions in the southern sky found none.** We took 184 stars that match an X-ray source inside a gamma-ray source without an identified origin, in the part of the sky that the ZTF telescope cannot see. 128 have at least 20 visits in Gaia DR4. The four clear periods all belong to known stars: three eclipsing pairs and one RR Lyrae. Another 40 stars show a false period close to 2 h, which comes from the way Gaia scans the sky. Anyone using Gaia light curves to look for short orbits should reject periods from 1.95 to 2.06 h unless other data confirm them.

## Find what you need

| You want | Go to |
|---|---|
| Every error, with the paper's value and a link | [`results/errors.csv`](results/errors.csv) |
| The 19 swapped proper motions | [`results/swapped_proper_motions.csv`](results/swapped_proper_motions.csv) |
| Possible duplicates | [`results/possible_duplicates.csv`](results/possible_duplicates.csv) |
| The redback candidates and the confirmed pulsars, side by side | [`results/redback_candidates.csv`](results/redback_candidates.csv) |
| The 184 southern stars and the verdict for each | [`results/southern_search.csv`](results/southern_search.csv) |
| Raw flags from the script | [`results/flags.csv`](results/flags.csv) |
| The message to the catalogue team | [`notice_to_atnf.md`](notice_to_atnf.md) |

## Reproduce

Download the catalogue package from the ATNF site, then:

```bash
python code/check.py psrcat.db
```

Python 3, no other packages. The script raises the main flags. A flag is not an error: large but correct values, such as the orbital decay of J1302-6350, are also flagged. The comparison with the papers was done separately.

## Limits

- Independent work, not peer reviewed. Not yet confirmed by the catalogue team.
- Some orbital decay values (−1.37, −10, 5.92, −2.3) may follow the habit of leaving out a power of ten. As plain numbers they are wrong.
- The redback comparison uses only five confirmed pulsars. A pulsar with an unusual companion is not excluded.
- The southern search can miss a companion that is faint or changes little: 56 of the 184 stars have too few visits, and 81 show no clear period.
- Errors that look plausible cannot be found this way, so the list is not complete.

## Cite and reuse

See [`CITATION.cff`](CITATION.cff). Please also cite the catalogue: Manchester et al. 2005, AJ 129, 1993. Code under the [MIT licence](LICENSE).
