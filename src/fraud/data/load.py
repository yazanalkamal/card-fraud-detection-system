# owner: agent
"""Read the 13 Parquet parts in data/raw into one pandas DataFrame.

Uses compact column types (category, small ints) so 24.9M rows fit in RAM.

Status: not written yet. The agent writes this in G1.
You must be able to explain it before it counts (see docs/ownership.md).
"""
