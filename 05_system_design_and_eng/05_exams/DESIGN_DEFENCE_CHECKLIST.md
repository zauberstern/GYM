# Design defence checklist

A recorded design defence for `SYS-601` passes when at least 10 of these 14 items are covered in the recording. The score sheet published with the recording gives the timestamp at which each item is covered, so a viewer can recount it. An item counts only if it is specific to the prompt; naming a technology without saying why does not count.

| # | Item | Counts when |
| :-: | :--- | :--- |
| 1 | Requirements | Functional and non-functional requirements are stated, with at least three numbers (users, requests per second, data size or latency target) |
| 2 | Capacity estimate | Storage and throughput are worked out with the arithmetic shown |
| 3 | Interface | The main API calls or messages are written down with their arguments |
| 4 | Data model | The main records, their keys and their access patterns are given |
| 5 | Partitioning | The partition key is chosen and the effect of a hot key is discussed |
| 6 | Replication | The replication scheme is named and the consistency model it gives is stated |
| 7 | Node failure | What happens when one node dies mid-request is traced step by step |
| 8 | Network partition | Behaviour on each side of a partition is stated, with what is given up |
| 9 | Retries and idempotency | Duplicate delivery is handled and the mechanism is named |
| 10 | Backpressure | What happens at overload is stated: queue bounds, shedding or rate limits |
| 11 | Bottleneck | The first component to saturate is identified with a number |
| 12 | Trade-off | At least one alternative design is described and rejected for a stated reason |
| 13 | Observability | An availability or latency target is set, with the metrics that show whether it is met |
| 14 | Cost | A rough monthly cost is estimated from the capacity numbers |

The AI model that asks follow-up questions does not mark the defence. Its questions are part of the recording.
