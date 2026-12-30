# System Design Interview: An Insider's Guide (volume 1): Assignment Sheets

`SYS-601` · Alex Xu · Second edition, 2020, independently published; 16 chapters · [course reading page](README.md) · [test forms](xu_vol1.tests.md) · [answer key](xu_vol1.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Estimates, rate limits, consistent hashing and the first building blocks

`SYS-601/xu_vol1/u01` · read: Chapters 1 to 7: scaling a single server, back-of-the-envelope estimation, the interview framework, rate limiter, consistent hashing, key-value store, unique ID generator · 6 hours

**Before reading, attempt these two questions.**

1. A service receives 100 million requests a day. What is the average rate in requests per second, to the nearest hundred?
2. Why does placing keys with `hash(key) mod N` move most keys when a server is added, and what does consistent hashing change?

**Worked example.** A photo service has 50 million daily active users. Each uploads 2 photos a day of 1.5 MB on average and views 60 photos a day. Peak traffic is 3 times the average. Find the average upload rate, the peak view rate, and the raw storage added per year with 3 copies of each photo (decimal units, 365 days).

1. Uploads per day: $50 \times 10^6 \times 2 = 10^8$. Per second: $10^8 / 86400 \approx 1157$.
2. Views per day: $50 \times 10^6 \times 60 = 3 \times 10^9$. Per second: about 34,700 on average, so about 104,000 at peak.
3. Storage per day: $10^8 \times 1.5$ MB = 150 TB. Per year: $150 \times 365 = 54750$ TB = 54.75 PB.
4. With 3 copies: $3 \times 54.75 = 164.25$ PB a year.

Answer: About 1,160 uploads per second on average, about 104,000 views per second at peak, and about 164 PB of raw storage a year.

**Now you, with some steps given.** A token bucket holds at most 20 tokens and is refilled at 5 tokens per second. It is full at t = 0. A burst of 30 requests arrives at t = 0 and a burst of 12 requests arrives at t = 2 s. How many requests of each burst are accepted?

1. Each accepted request removes one token; a request that finds no token is rejected.
2. At t = 0 the bucket has 20 tokens, so 20 of the 30 are accepted and the bucket is empty.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a capacity estimate comes before the first box of a design, and what each number decides.

Sit it: `make sit UNIT=SYS-601/xu_vol1/u01`
