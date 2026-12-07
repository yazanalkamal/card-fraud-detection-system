---
gate: G6
status: locked
---

# G6 Operate

**Ships:** proof the live service is fast, watched and understood.

## Build

- Locust load test on the live service.
- Shadow mode: the model that did not ship scores the same requests silently.
- BigQuery: request logs + drift window, partitioned by MONTH, clustered by card.
- Drift report on a later time window (my PSI first, Evidently optional).
- Alert on error rate and p95.

## Done when

Each box needs a proof link (file, ledger row, run, PR) before it is ticked.

- [ ] Latency vs users chart, with the bottleneck named and proven.  
  proof: 
- [ ] Shadow comparison table.  
  proof: 
- [ ] Top drifted features.  
  proof: 
- [ ] One BigQuery query with its bytes scanned recorded.  
  proof: 
- [ ] An alert fired after I broke the service on purpose.  
  proof: 
- [ ] One-page postmortem.  
  proof: 
- [ ] Every plan of this gate is done, every file passed review in [[ownership]].  
  proof: 
- [ ] Bug drill closed and logged in the [[ledger]].  
  proof: 

## Decisions I own (each goes into a plan, in my words)

- [ ] The load shape for the load test
- [ ] The drift windows and PSI bins
- [ ] Alert thresholds (error rate, p95)
- [ ] What to break on purpose

## Files (Claude writes them after my plan; I review each one)

- `src/fraud/serving/shadow.py`
- `src/fraud/drift/psi.py`
- `tests/unit/test_psi.py`
- `infra/main/monitoring.tf`, `bigquery.tf`
- `loadtest/locustfile.py` (live target)

## Concepts I learn here (just in time)

- Load testing and finding a bottleneck
- Shadow deployment
- Drift and PSI
- Alerts and SLOs
- BigQuery partitions and bytes billed
- Writing a postmortem

## Notes
