# Blockchain Ledger (Python)

A blockchain / distributed ledger implemented from scratch in Python. No external blockchain libraries: the block structure, hashing, chaining and validation are all built by hand to show the underlying mechanics.

Built for **CST8400 – Analysis and Design using Emerging Technologies** at Algonquin College. Solo work.

## What it does

- **Block** with `index`, `timestamp`, a stored transaction, and a `previous_hash` link
- **SHA-256 hashing** of each block, chained to the previous block
- **Transaction** model held inside each block
- **Chain** logic: genesis block, append new blocks, and validate integrity end to end

## Files

| File | Role |
|------|------|
| `block.py` | Block object, computes its own SHA-256 hash |
| `transaction.py` | Transaction data model |
| `blockchain.py` | Chain: build, append, and validate blocks |
| `main.py` | Demo entry point |

## Run

```bash
python main.py
```

Requires Python 3. No third-party dependencies.

## Author

Rachid Hankir — [LinkedIn](https://www.linkedin.com/in/rachid-hankir-32a53314b)
