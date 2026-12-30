# Release It! Design and Deploy Production-Ready Software: Test Forms

`SYS-601` · [assignment sheets](release_it.md) · [answer key](release_it.key.md)

Closed book, on paper, timed. `make sit` picks the form for a first sitting from the public beacon; the second sitting, 7 days or more later, is the other form. Each form is two problems of 5 points and the unit's explanation for 5: 15 points, 12 to pass.

## u01: Stability antipatterns

`SYS-601/release_it/u01`

**Form A**

- **a1.** A service has a pool of 150 request threads and receives 600 requests per second; each normally takes 40 ms. One fifth of the requests call a downstream system that stops answering. With no timeout, how long until the pool is exhausted? With a 250 ms timeout on the downstream call, how many threads are in use in steady state? What is the longest timeout that still fits the pool?
- **a2.** Twelve identical instances behind a load balancer each fail above 500 requests per second. Total load is a steady 4,200 requests per second, shared evenly. How many instance failures can the cluster survive, what is the load per instance after one more, and what is the antipattern called?

**Form B**

- **b1.** A service has a pool of 300 request threads and receives 1,000 requests per second; each normally takes 30 ms. One tenth of the requests call a downstream system that stops answering. With no timeout, how long until the pool is exhausted? With a 500 ms timeout on the downstream call, how many threads are in use in steady state? What is the longest timeout that still fits the pool?
- **b2.** Twenty identical instances behind a load balancer each fail above 800 requests per second. Total load is a steady 12,000 requests per second, shared evenly. How many instance failures can the cluster survive, what is the load per instance after one more, and what is the antipattern called?

**Explain (both forms).** Explain why a slow response in a lower layer spreads upward while a fast failure does not.

## u02: Stability patterns

`SYS-601/release_it/u02`

**Form A**

- **a1.** A gateway must answer within 1,500 ms and spends 100 ms on its own work. It calls service S, which spends 150 ms and queries a database with a timeout of t, at most 2 attempts and a 50 ms pause between them. What is the largest t for which S always finishes within the time the gateway can give it? What is it with 3 attempts and pauses of 50 and 100 ms?
- **a2.** A request passes through 3 layers and each layer makes up to 3 attempts on failure. The bottom layer normally receives 400 requests per second and now fails every call. What load does it receive? What is the most it receives if each layer may add at most 10% retries on top of its incoming calls?

**Form B**

- **b1.** A gateway must answer within 3,000 ms and spends 200 ms on its own work. It calls service S, which spends 400 ms and queries a database with a timeout of t, at most 2 attempts and a 100 ms pause between them. What is the largest t for which S always finishes within the time the gateway can give it? What is it with 3 attempts and pauses of 100 and 200 ms?
- **b2.** A request passes through 4 layers and each layer makes up to 2 attempts on failure. The bottom layer normally receives 250 requests per second and now fails every call. What load does it receive? What is the most it receives if each layer may add at most 20% retries on top of its incoming calls?

**Explain (both forms).** Explain how a timeout, a circuit breaker and a bulkhead each limit the damage from one failing dependency, and why all three are used together.
