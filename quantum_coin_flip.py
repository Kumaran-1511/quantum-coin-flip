"""Quantum Coin Flip and Dice Roller (Project 2).
Install: pip install qiskit matplotlib pylatexenc
"""
import matplotlib.pyplot as plt
from qiskit import QuantumCircuit
from qiskit.primitives import StatevectorSampler

SHOTS = 1024                  # number of coin flips
sampler = StatevectorSampler()  # ideal simulator


def make_circuit(n_qubits):
    """H gate on every qubit, then measure."""
    qc = QuantumCircuit(n_qubits)
    qc.h(range(n_qubits))     # superposition
    qc.measure_all()          # collapse to 0 or 1
    return qc


def run(qc, shots):
    """Return one measured bitstring per shot."""
    job = sampler.run([qc], shots=shots)
    return job.result()[0].data.meas.get_bitstrings()


def roll_dice(n_rolls):
    """3 qubits give 0-7. Reject 0 and 7."""
    rolls = []
    qc = make_circuit(3)
    while len(rolls) < n_rolls:
        for bits in run(qc, n_rolls):
            value = int(bits, 2)   # binary to number
            if 1 <= value <= 6:
                rolls.append(value)
    return rolls[:n_rolls]


def bar_chart(labels, values, title, filename):
    """Draw, save and show a bar chart."""
    plt.figure(figsize=(7, 4))
    bars = plt.bar(labels, values, color="gray")
    plt.bar_label(bars)
    plt.title(title)
    plt.ylabel("Count")
    plt.tight_layout()
    plt.savefig(filename, dpi=160)
    plt.show()


# 1. Coin flip
coin = make_circuit(1)
print(coin.draw("text"))
bits = run(coin, SHOTS)
heads, tails = bits.count("0"), bits.count("1")
print("Coin: heads =", heads, " tails =", tails)
bar_chart(["Heads (0)", "Tails (1)"], [heads, tails],
          "Quantum coin flip, 1024 shots", "coin_flip.png")

# 2. Dice roll
dice = roll_dice(600)
counts = [dice.count(face) for face in range(1, 7)]
print("Dice counts for faces 1-6:", counts)
bar_chart(list("123456"), counts,
          "Quantum dice, 600 rolls", "dice_roll.png")

# 3. Random number from 0 to 255
number = int(run(make_circuit(8), 1)[0], 2)
print("Random 8-bit number:", number)
