# Release It! Design and Deploy Production-Ready Software: Assignment Sheets

`SYS-601` · Michael T. Nygard · Pragmatic Bookshelf, second edition, 2018 · [course reading page](README.md) · [test forms](release_it.tests.md) · [answer key](release_it.key.md)

Work each unit in order. Attempt the opening questions before reading. Do not open the test forms until you sit them.

<a id="u01"></a>

## u01: Stability antipatterns

`SYS-601/release_it/u01` · read: Chapter 4: integration points, chain reactions, cascading failures, users, blocked threads, self-denial attacks, scaling effects, unbalanced capacities, dogpile, force multiplier, slow responses, unbounded result sets · 5 hours

The edition's own exercises: Use the numbers of one form as the load profile of the second failure lab.

**Before reading, attempt these two questions.**

1. Why is a dependency that answers slowly more dangerous to its caller than one that refuses connections?
2. What is a cascading failure?

**Worked example.** A service has a pool of 200 request threads and receives 400 requests per second; each normally takes 50 ms. A quarter of the requests call a downstream system. That system stops answering and the calls have no timeout. How long until the pool is exhausted, what happens to the requests that never use the downstream system, and which antipatterns are at work?

1. Requests that do not call downstream: 300 per second at 50 ms each occupy $300 \times 0.05 = 15$ threads.
2. That leaves 185 threads. Calls to the hung system arrive at 100 per second and never return.
3. The pool is full after $185 / 100 = 1.85$ s.
4. From then on every request waits for a thread, including the three quarters that have nothing to do with the broken system.
5. An integration point failed slowly, the caller's threads blocked, and the failure cascaded to the caller.

Answer: The pool is exhausted after about 1.85 s and then all requests fail. Integration point, blocked threads, cascading failure.

**Now you, with some steps given.** Eight identical instances behind a load balancer each fail above 1,200 requests per second. Total load is a steady 7,200 requests per second. Instances die one at a time and the load is shared evenly among the rest. After which failure do the survivors exceed their limit, and what is the antipattern called?

1. With 8 instances each carries 900 per second, 75% of its limit.
2. With 7 instances each carries about 1,029.

2 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain why a slow response in a lower layer spreads upward while a fast failure does not.

Sit it: `make sit UNIT=SYS-601/release_it/u01`

<a id="u02"></a>

## u02: Stability patterns

`SYS-601/release_it/u02` · read: Chapter 5: timeouts, circuit breaker, bulkheads, steady state, fail fast, let it crash, handshaking, test harnesses, decoupling middleware, shed load, create back pressure, governor · 5 hours

The edition's own exercises: Implement the breaker of the faded example and replay its trace as a test.

**Before reading, attempt these two questions.**

1. Name the three states of a circuit breaker and what moves it from one to the next.
2. What does a bulkhead protect, and how?

**Worked example.** A user request has a deadline of 2,000 ms. Service A spends 200 ms on its own work and calls B. B spends 300 ms and calls C with a 400 ms timeout, one retry and a 100 ms pause before the retry. What is B's worst-case time, what timeout should A set on B, and may A also retry B once?

1. C in the worst case: $400 + 100 + 400 = 900$ ms.
2. B in the worst case: $300 + 900 = 1200$ ms.
3. A has $2000 - 200 = 1800$ ms for B, so its timeout on B must be at least 1,200 and at most 1,800 ms; 1,500 ms leaves a margin.
4. Two attempts at up to 1,200 ms each could take 2,400 ms, more than the 1,800 ms available, so A must not retry B. Retries belong at one layer only.

Answer: B needs up to 1,200 ms; A's timeout on B lies between 1,200 and 1,800 ms; A cannot retry B within the deadline.

**Now you, with some steps given.** A circuit breaker opens after 5 consecutive failures, stays open for 10 s and then lets one trial call through. The dependency is down from t = 0 to t = 20 s. Calls are attempted at t = 0, 1, 2, 3, 4, 6, 9, 14 and 24 s. Which calls reach the dependency, which fail fast, and when does the breaker close?

1. The calls at t = 0 to 4 reach the dependency and fail; the fifth failure opens the breaker at t = 4 s.
2. The breaker is open until t = 14 s, so the calls at 6 and 9 s fail fast.

3 more step(s) are yours. The answer is in the key.

**To explain at the sitting.** Explain how a timeout, a circuit breaker and a bulkhead each limit the damage from one failing dependency, and why all three are used together.

Sit it: `make sit UNIT=SYS-601/release_it/u02`
