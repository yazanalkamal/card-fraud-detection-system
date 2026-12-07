# Dataset: CardHistory-Fraud

Checked during setup. Facts only, from the dataset's own pages.

| Fact | Value |
|---|---|
| Data | [huggingface.co/datasets/toloka/CardHistory-Fraud](https://huggingface.co/datasets/toloka/CardHistory-Fraud) |
| Code + evaluate.py | [github.com/Toloka/CardHistory-Fraud](https://github.com/Toloka/CardHistory-Fraud) |
| License | Apache-2.0 (data + code). GeoNames coordinates CC BY 4.0. |
| Files | `data/part-00..12.parquet`, `episodes.parquet`, `reissues.parquet`, `FINGERPRINT.json`, `baselines/` |
| Rows | 24,937,300 |
| Columns | 19 (see [[columns]]) |
| Fraud rate | 0.42% (105,740 rows, of which 29,520 are IBM's original fraud) |
| Train | before 2018 + Jan-Jun 2018 for 80% of cards (21,766,782 rows) |
| Validation | Jan-Jun 2018 for the other 20% of cards (786 cards, 165,592 rows) |
| Test | Jul 2018 - Mar 2020 (3,004,926 rows, 5,205 cards) |
| Official metric | fraud caught while alerts hold at most 5 legit per caught fraud |

## Published baselines (fraud caught %, headline)

All use the last **128** transactions. This project uses **20**.

| Model | Fraud caught |
|---|---|
| Teacher transformer 5M | 85.0 |
| Student 2.6M (distilled) | 85.0 |
| Student 0.4M (distilled) | 83.6 |
| Student 0.4M (labels only) | 79.7 |
| XGBoost, 46 hand-made features | 76.1 |

## Known limits (from the dataset card)

- Synthetic data. Labels are complete and immediate (real banks: days to months later).
- No device, IP, 3-D Secure or login signals.
- Fraud rate is higher than real portfolios (under 0.1%).

## Download (you do this, Gate 0)

```powershell
uvx --from huggingface_hub hf download toloka/CardHistory-Fraud --repo-type dataset --local-dir data/raw
```
