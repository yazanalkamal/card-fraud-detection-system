---
gate: G4
status: locked
---

# G4 Sequence model

**Ships:** a transformer challenger and a written ship decision.

## Build

- Sequences of the last 20 transactions (`models/sequence/dataset.py`).
- Transformer: 2 layers, about 0.5M params (`models/sequence/model.py`).
- Training loop on the local RTX 5070: early stopping, checkpoints, resume (`train.py`).
- Stretch: history 20 vs 128. Stretch: embedding blend into LightGBM.

## Done when

Each box needs a proof link (file, ledger row, run, PR) before it is ticked.

- [ ] Resume is proven: training stopped on purpose and continued from a checkpoint.  
  proof: 
- [ ] All models on the same test split: metrics, CPU latency per request, model size.  
  proof: 
- [ ] Ship decision written (decision note). Any outcome is fine if numbers support it.  
  proof: 
- [ ] Every plan of this gate is done, every file passed review in [[ownership]].  
  proof: 
- [ ] Bug drill closed and logged in the [[ledger]].  
  proof: 

## Decisions I own (each goes into a plan, in my words)

- [ ] Sequence inputs and how categories are encoded
- [ ] Model shape within about 0.5M params
- [ ] Early-stopping metric and patience
- [ ] Which model ships, and why

## Files (Claude writes them after my plan; I review each one)

- `src/fraud/models/sequence/dataset.py`
- `src/fraud/models/sequence/model.py`
- `src/fraud/models/sequence/train.py`
- `src/fraud/models/sequence/blend.py` (stretch)
- `tests/unit/test_sequence.py`
- `src/fraud/pipelines/compare.py`

## Concepts I learn here (just in time)

- Embeddings for categories (merchant, MCC)
- Attention and padding masks
- Overfitting and early stopping
- Checkpoints and resume
- GPU training vs CPU serving

## Notes
