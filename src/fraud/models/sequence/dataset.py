# owner: me
"""Turn each card's history into fixed-size sequences for the transformer.

What it must do:
- For each payment: the card's last HISTORY_LEN (20) transactions before it,
  plus the payment itself, as numbers the model can read.
- Pad cards that have fewer than 20 transactions, and mark the padding.
- Be a PyTorch Dataset so a DataLoader can batch it.

Rules:
- No transaction from after the payment may enter its sequence.
- Encodings (for merchant, MCC, city...) are learned from TRAIN only.
"""

# TODO(me) [G4]: write the sequence builder and the Dataset class.
