


from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator
import matplotlib.pyplot as plt
import os

def generate_qrng(bits=8):
    qc = QuantumCircuit(bits, bits)
    qc.h(range(bits))
    qc.measure(range(bits), range(bits))

    simulator = AerSimulator()
    compiled = transpile(qc, simulator)
    result = simulator.run(compiled, shots=1).result()
    counts = result.get_counts()
    bin_str = list(counts.keys())[0]
    return int(bin_str, 2), counts

def plot_distribution(counts):
    plt.bar(counts.keys(), counts.values())
    plt.title("Quantum Random Output Distribution")
    os.makedirs("output", exist_ok=True)
    plt.savefig("output/random_distribution.png")

if __name__ == "__main__":
    number, counts = generate_qrng(8)
    print(f"Random number generated: {number}")
    plot_distribution(counts)

def plot_distribution(counts):
    plt.bar(counts.keys(), counts.values())
    plt.title("Quantum Random Output Distribution")
    os.makedirs("output", exist_ok=True)
    plt.savefig("output/random_distribution.png")

if __name__ == "__main__":
    number, counts = generate_qrng(8)
    print(f"Random number generated: {number}")
    plot_distribution(counts)
