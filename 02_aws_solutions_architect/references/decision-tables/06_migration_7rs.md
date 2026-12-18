# Migration Strategy — 7 Rs Decision Table

| R | Meaning | Choose when | Typical AWS path |
|---|---------|-------------|------------------|
| **Rehost** | Lift-and-shift | Speed, little change, exit DC fast | MGN, EC2, VM import patterns |
| **Replatform** | Lift-tinker-shift | Minor cloud benefits without rewrite | Managed DB (RDS), containers lightly |
| **Repurchase** | Move to SaaS | Commodity capability better bought | Replace self-hosted with SaaS |
| **Refactor / Re-architect** | Redesign for cloud-native | Scale, agility, long-term cost; time available | Microservices, Lambda, purpose-built DBs |
| **Retire** | Turn off | Redundant / unused | Decommission |
| **Retain** | Leave as-is (often on-prem) | Not ready / mainframe / latency | Hybrid connectivity |
| **Relocate** | Hypervisor-level move (VMware→VMware on AWS etc.) | Keep ops model, change location | VMware Cloud on AWS style cues |

## Wave planning cues

1. Discover & assess dependencies first (ADS / migration evaluator style tools).  
2. Start with low-risk / low-dependency waves.  
3. Don’t refactor everything in wave 1 if timeline is hard — **rehost then modernize** is a valid Pro answer when constraints say so.

## One-line rules

- **Time pressure + little change → Rehost**  
- **Need managed ops win without rewrite → Replatform**  
- **Strategic cloud-native + budget/time → Refactor**  
- **Unused → Retire**; **can’t move yet → Retain**
