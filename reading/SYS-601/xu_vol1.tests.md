# System Design Interview: An Insider's Guide (volume 1): Test Forms

`SYS-601` · [assignment sheets](xu_vol1.md) · [answer key](xu_vol1.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Estimates, rate limits, consistent hashing and the first building blocks

`SYS-601/xu_vol1/u01`

**Form A**

- **a1.** A URL shortener stores 200 million new links a month (30 days), serves 50 redirects for every new link, keeps links for 5 years and needs 500 bytes per link. Give the average write rate, the average read rate, the total storage after 5 years, and the shortest code length over the 62 characters a to z, A to Z, 0 to 9 that can name every link.
- **a2.** A hash ring has positions 0 to 99. Servers sit at A = 15, B = 45, C = 80, and a key belongs to the first server at or after its position, going clockwise and wrapping round. Place the keys at positions 5, 20, 44, 50, 85 and 95. Then server B is removed: which keys move, and where to?

**Form B**

- **b1.** A chat service has 20 million daily active users who each send 40 messages a day of 200 bytes. Peak traffic is 4 times the average and messages are kept for 3 years (1,095 days). Give the average message rate, the peak rate, the storage added per day and the total storage after 3 years, before replication.
- **b2.** A hash ring has positions 0 to 359. Servers sit at A = 40, B = 130, C = 250, and a key belongs to the first server at or after its position, going clockwise and wrapping round. Place the keys at positions 10, 100, 135, 200, 300 and 355. Then a server D is added at 180: which keys move, and where from?

**Explain (both forms).** Explain why a capacity estimate comes before the first box of a design, and what each number decides.
