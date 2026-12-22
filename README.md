# Quantum Coin Flip and Dice Roller

1M1B Quantum Computing Internship, Basic level (handbook Project 2).

## What it does
- Flips a quantum coin 1024 times (1 qubit)
- Rolls a fair 1-6 die 600 times (3 qubits, 0 and 7 rejected)
- Generates a number from 0 to 255 (8 qubits)

## Run in Google Colab (no installation)
1. [Open the notebook in Google Colab](https://colab.research.google.com/github/Kumaran-1511/quantum-coin-flip/blob/main/quantum_coin_flip.ipynb).
2. Choose Runtime > Run all and allow the dependencies to install.

## Run on a computer (Python 3.10 or newer)
    pip install qiskit matplotlib pylatexenc
    python quantum_coin_flip.py
Close each chart window to continue.

## Files
- quantum_coin_flip.ipynb: notebook for Colab
- quantum_coin_flip.py: same code as a script
- `coin_flip.svg`, `dice_roll.svg`: charts from the verified Colab run below.
- Running the notebook or script also produces `coin_flip.png` and `dice_roll.png`.

## Verified Colab run (22 December 2026)

All six code cells executed successfully using Qiskit 2.6.3 and the StatevectorSampler.

- Coin: 547 heads and 477 tails (1,024 total).
- Dice: 106, 105, 84, 95, 111, 99 (600 total; faces 1–6 in order).
- Random 8-bit number: 211.

![Coin flip results](coin_flip.svg)

![Dice roll results](dice_roll.svg)


## Note
Results change on every run. This is an ideal simulator that uses classical
pseudo-random numbers to imitate measurement. Do not use it for passwords or keys.
