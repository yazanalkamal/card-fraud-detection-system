# Column roles

Roles: **target**, **input**, **leakage**, **id**, **ignore**.
Must match `src/fraud/data/columns.py`.

| Column | Type | Role | Why (one line) |
|---|---|---|---|
| `row_id` | int64 | | |
| `user` | int64 | | |
| `card_index` | int8 | | |
| `card` | int64 | | |
| `timestamp` | timestamp[ms] | | |
| `amount` | float64 | | |
| `use_chip` | string | | |
| `mcc` | int32 | | |
| `merchant_id` | int64 | | |
| `merchant_city` | string | | |
| `merchant_state` | string | | |
| `errors` | string | | |
| `is_fraud` | int8 | | |
| `scenario_id` | int8 | | |
| `scenario` | string | | |
| `origin` | string | | |
| `split` | string | | |
| `episode` | int32 | | |
| `is_probe` | bool | | |
