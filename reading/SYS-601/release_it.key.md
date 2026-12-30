# Release It! Design and Deploy Production-Ready Software: Answer Key

`SYS-601` · [assignment sheets](release_it.md) · [test forms](release_it.tests.md)

Mark your own work as a stranger would. Partial credit is allowed; a part with no visible working gets none.

## u01: Stability antipatterns

**Opening questions**

1. A refusal returns at once and frees the calling thread. A slow answer holds the caller's thread, connection and memory for the whole wait, so the caller runs out of them and stops serving everything.
2. A failure in one layer that causes the layer calling it to fail as well, usually because the callers exhaust threads or connections while waiting on the broken layer.

**The steps left to you**

1. Work out the load per instance with 6 and with 5 survivors.
2. State how many failures the cluster survives and why the next one takes down all the others.

Answer: With 6 survivors each carries exactly 1,200; with 5 each carries 1,440. The cluster survives 2 failures; the third pushes every survivor over its limit, so they fail one after another: a chain reaction.

**Form A**

- **a1.** Other requests: $480 \times 0.04 = 19.2$ threads, leaving 130.8. Hung calls arrive at 120 per second: exhausted after $130.8 / 120 \approx 1.09$ s. With a 250 ms timeout the hung calls hold $120 \times 0.25 = 30$ threads, 49.2 in total. Longest timeout: $130.8 / 120 \approx 1.09$ s; anything longer fills the pool.
- **a2.** The survivors must number at least $4200 / 500 = 8.4$, so 9: the cluster survives 3 failures (467 per second each). After a fourth, 8 instances carry 525 each, above the limit, and the rest fail in turn: a chain reaction.

**Form B**

- **b1.** Other requests: $900 \times 0.03 = 27$ threads, leaving 273. Hung calls arrive at 100 per second: exhausted after 2.73 s. With a 500 ms timeout the hung calls hold $100 \times 0.5 = 50$ threads, 77 in total. Longest timeout: 2.73 s; anything longer fills the pool.
- **b2.** The survivors must number at least $12000 / 800 = 15$: the cluster survives 5 failures (exactly 800 each). After a sixth, 14 instances carry about 857 each, above the limit, and the rest fail in turn: a chain reaction.

**Explanation: one point for each**

- Each waiting call holds a thread, a connection and memory in the caller for as long as it waits.
- Threads in use equal arrival rate times time held, so a longer wait at the same rate needs more threads.
- When the pool is empty the caller cannot serve any request, including ones that do not need the slow dependency.
- The caller now looks slow to its own callers, and the same thing repeats one layer up.
- A fast failure returns the thread at once, so the caller keeps capacity and can degrade or use a fallback.

## u02: Stability patterns

**Opening questions**

1. Closed: calls pass and failures are counted; reaching the threshold opens it. Open: calls fail at once without reaching the dependency; after a set time it becomes half-open. Half-open: a trial call passes; success closes the breaker, failure opens it again.
2. It protects the rest of a system from one failing part by giving each part its own limited pool of threads, connections or servers, so a failure can use up only its own share.

**The steps left to you**

1. Decide what happens to the call at t = 14 s and what state follows.
2. Decide what happens to the call at t = 24 s.
3. Count the calls that reached the dependency and those that failed fast.

Answer: The call at 14 s is the trial; it fails and the breaker opens again until 24 s. The call at 24 s is the next trial; it succeeds and the breaker closes. Seven calls reached the dependency (0, 1, 2, 3, 4, 14, 24) and two failed fast (6, 9).

**Form A**

- **a1.** The gateway can give S 1,400 ms. Two attempts: $150 + 2t + 50 \leq 1400$, so t is at most 600 ms. Three attempts: $150 + 3t + 150 \leq 1400$, so t is at most about 366 ms.
- **a2.** Each layer multiplies attempts by 3: $3^3 = 27$ times, so 10,800 requests per second. With a 10% retry budget per layer the factor is $1.1^3 = 1.331$, so about 532 per second.

**Form B**

- **b1.** The gateway can give S 2,800 ms. Two attempts: $400 + 2t + 100 \leq 2800$, so t is at most 1,150 ms. Three attempts: $400 + 3t + 300 \leq 2800$, so t is at most 700 ms.
- **b2.** Each layer multiplies attempts by 2: $2^4 = 16$ times, so 4,000 requests per second. With a 20% retry budget per layer the factor is $1.2^4 \approx 2.07$, so about 518 per second.

**Explanation: one point for each**

- A timeout bounds how long one call can hold a thread, so the threads held are at most call rate times timeout.
- A circuit breaker stops making calls that are almost certain to fail, so callers fail fast and the dependency gets room to recover.
- A bulkhead caps the threads or connections one dependency may use, so the others keep their share.
- A timeout alone still costs the full wait on every call during an outage; the breaker removes that cost.
- Each needs a stated fallback and a metric: what the user gets when the call is refused, and a count of timeouts, open breakers and rejected calls.
