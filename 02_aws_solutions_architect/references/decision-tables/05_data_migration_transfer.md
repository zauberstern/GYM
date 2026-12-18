# Data Migration & Transfer Decision Table

## Move data to AWS

| Option | Best for | Constraints |
|--------|----------|-------------|
| **VPN** | Modest ongoing sync / encrypted Internet path | Bandwidth & variability |
| **Direct Connect** | Sustained high volume / consistent network | Lead time, cost |
| **S3 Transfer Acceleration** | Long-distance object uploads via edge | Not a full DC migration plan |
| **AWS DataSync** | Periodic/online file system / NFS/SMB/S3 sync | Agent where needed |
| **Transfer Family** | SFTP/FTPS/FTP user protocols into S3/EFS | Protocol compatibility requirement |
| **Snowball Edge / Snow family** | Large offline / constrained network migrations | Logistics; not tiny datasets |
| **Snowmobile** | Exabyte-scale (rare exam extreme) | Extreme volume only |
| **DMS** | Database migration/replication (homogeneous/hetero) | Schema Conversion Tool when hetero |
| **Application Migration Service / CloudEndure lineage** | Lift-and-shift servers | Rehost waves |
| **AWS Backup / replication features** | Ongoing protection more than initial migration | |

## Cutover cues

| Cue in question | Lean toward |
|-----------------|-------------|
| “Limited bandwidth / petabytes / tight window” | Snow + staging |
| “Continuous replication then cutover” | DMS CDC / DMS migration patterns |
| “Keep FTP clients” | Transfer Family |
| “Ongoing hybrid file access” | Storage Gateway / DataSync / FSx File Gateway patterns |

## One-line rules

1. Match **tool to constraint**: bandwidth, protocol, DB vs files vs VMs, one-time vs continuous.  
2. **DX** for steady pipe; **Snow** when network cannot finish in window.  
3. DB hetero migration → **DMS + SCT** story.
