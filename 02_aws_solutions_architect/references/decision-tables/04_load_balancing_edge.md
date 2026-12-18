# Load Balancing & Edge Decision Table

## Load balancers

| LB | Layer | Use when | Not when |
|----|-------|----------|----------|
| **ALB** | L7 HTTP/S | Path/host routing, microservices, WAF association, OIDC | Ultra-low latency TCP/UDP non-HTTP |
| **NLB** | L4 TCP/UDP/TLS | Static IP, extreme performance, private link targets | Complex HTTP content routing |
| **GWLB** | L3/L4 bump-in-wire | Third-party appliances (firewall/IDS) transparently | Simple web app load balancing |

## Edge / traffic entry

| Service | Use when |
|---------|----------|
| **CloudFront** | Cache static/dynamic at edge, HTTPS, WAF, geo, OAC to S3 |
| **Global Accelerator** | Non-HTTP or anycast static IPs, improve global anycast routing to Regions |
| **API Gateway** | API front door, auth, throttling, serverless backends |
| **Route 53** | DNS policy: failover, latency, geolocation, weighted, multi-value |

## Signing / private S3 access

| Mechanism | Cue |
|-----------|-----|
| S3 pre-signed URL | Temporary object access for client upload/download |
| CloudFront signed URL/cookie | Time-limited access via CDN |
| OAC/OAI | CloudFront-only access to S3 origin (prefer OAC modern) |

## One-line rules

1. **HTTP features / path routing → ALB**; **performance/static IP/non-HTTP → NLB**; **inline appliances → GWLB**.  
2. **Cache & edge HTTP → CloudFront**; **global anycast / mixed protocols → Global Accelerator**.  
3. Don’t put CloudFront where the bottleneck is origin compute with uncacheable personalized everything — unless using dynamic acceleration patterns intentionally.
