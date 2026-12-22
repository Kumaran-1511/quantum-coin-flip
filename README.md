# Quantum Coin Flip and Dice Roller

1M1B Quantum Computing Internship, Basic level (handbook Project 2).

## What it does
- Flips a quantum coin 1024 times (1 qubit)
- Rolls a fair 1-6 die 600 times (3 qubits, 0 and 7 rejected)
- Generates a number from 0 to 255 (8 qubits)

## Run in Google Colab (no installation)
1. Open https://colab.research.google.com
2. File > Upload notebook > choose quantum_coin_flip.ipynb
3. Runtime > Run all

## Run on a computer (Python 3.10 or newer)
    pip install qiskit matplotlib pylatexenc
    python quantum_coin_flip.py
Close each chart window to continue.

## Files
- quantum_coin_flip.ipynb: notebook for Colab
- quantum_coin_flip.py: same code as a script
- coin_flip.png, dice_roll.png: charts generated when you run the script or notebook

## Note
Results change on every run. This is an ideal simulator that uses classical
pseudo-random numbers to imitate measurement. Do not use it for passwords or keys.
