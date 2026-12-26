# Rule for practice and test stations (second candidate: one hand, two instruments)

Written before any daily file of this candidate was opened.

- Station: GHCN-Daily, id begins with USC (volunteer network of the USA), TMAX, TMIN and PRCP all listed from 1950 or earlier to 2000 or later.
- The first hex digit of SHA-256 of the id: 0 to 3 is practice, 4 to f is test. In each group stations are taken in the order of the whole hash.
- This worker opens practice stations only. Of the test group only the number is counted.
- Years looked at: 1950 to 2010.
