Subject: Possible errors in PSRCAT 2.9.0

Dear catalogue team,

Thank you for maintaining the catalogue. While checking version 2.9.0 for internal consistency, I found some values that do not match the papers they cite.

1. Proper motions from msk+24 (arXiv:2312.07471, Table 4): PMELONG and PMELAT are swapped in 19 pulsars: J0214+5222, J0406+3039, J0509+3801, J0645+5158, J0742+4110, J1125+7819, J1221-0633, J1327+3423, J1434+7257, J1628+4406, J1641+8049, J1710+4923, J1806+2819, J1816+4510, J1938+6604, J1955+6708, J2022+2534, J2123+5434, J2150-0326.
Example: for J1434+7257 the paper gives mu_lambda = 7.31 and mu_beta = -7.1; the catalogue has PMELONG = -7.1 and PMELAT = 7.31. The PMRA/PMDEC from flm+23 convert to (7.1, -5.3), which supports the paper's order.

2. Positions:
J1244-4708, J1816-0518, J0535-0231: the minus sign of DECJ is missing.
J0514-4002E: RAJ is 05:28:14.737, should be 05:14:06.737.
J1431-6328: RAJ is 14:13:21.23, should be 14:31:21.23.

3. Timing and orbital parameters:
J0514-4002E: F1 holds the F2 value (7.3E-26); the paper gives F1 = -6.1727E-15.
J0214+5222: T0 is -2.1E-13, should be 56638.6460.
J1728-4608: PBDOT is 3.35E-8, should be 3.35E-10.
J1803-6707: PBDOT 1.05E-19 is actually FB1.
J0402+4825: A1 = 6.82461 belongs to J1759+5036.
J1759+5036: TASC 57633.09399 is the epoch of periastron (T0).
J1701-3006D: T0 55037.8870641 is TASC.
J1838+0024: EPS1/EPS2 are those of J0622+0339; should be -2.31E-5 / -3.46E-5.
J1242-4712 and J1910-5320: FB0 is missing (3.57418936E-5 and 3.32132606E-5 Hz).
H3 without the factor 1E-6: J0514-4002E, J1012-4235, J1208-5936, J1952+2630.
PBDOT without the power of ten, unless this is intended: J0509+3801 (-1.37E-12), J1618-3921 (-2.26E-11), J1748-2446av (-10E-12), J1748-2446aw (5.92E-12).

4. Flux and width:
J1638-4417: S3000 is 7 mJy, should be 0.07 mJy.
J1327-6222: S700 is 16 mJy, should be 160 mJy.
J1910+1256: W50 is "014", should be 0.14 ms.

I also have a list of 35 pairs of entries that may be the same pulsar. These are only candidates.

The full tables, with a link to each paper, are here: https://github.com/liss-zy00/pulsar-catalogue-check

Best regards,
Lizzy
