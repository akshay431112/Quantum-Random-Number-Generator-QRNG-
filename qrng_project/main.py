
"""Quantum Random Number Generator (QRNG)

Usage examples:
    python main.py --bits 16 --out demo_output.json
    python main.py --bits 64 --format hex
"""
import argparse, json, os
try:
    from qiskit import QuantumCircuit, Aer, execute
    HAVE_QISKIT = True
except Exception:
    HAVE_QISKIT = False
import numpy as np

def generate_bits_qiskit(n_bits):
    """Generate n_bits using Qiskit local simulator (Aer)."""
    # We'll pack into groups of up to 32 qubits per circuit to avoid extremely large circuits.
    bits = []
    max_qubits = 20  # conservatively small so it runs on local aer
    remaining = n_bits
    while remaining > 0:
        q = min(remaining, max_qubits)
        qc = QuantumCircuit(q, q)
        qc.h(range(q))  # put each qubit into superposition
        qc.measure(range(q), range(q))
        backend = Aer.get_backend('qasm_simulator')
        job = execute(qc, backend=backend, shots=1)
        res = job.result().get_counts()
        key = next(iter(res.keys()))  # bitstring, qubit-0 is leftmost in qiskit result
        # Qiskit returns MSB...LSB string, convert to list of bits (left to right)
        bits.extend([int(b) for b in key[::-1]])  # reverse so index 0 is first measured qubit
        remaining -= q
    return bits[:n_bits]

def generate_bits_numpy(n_bits):
    """Classical numpy-based simulation of single-qubit Hadamard measurements.

    For each bit we prepare state (|0> + |1>)/sqrt(2) and measure -> unbiased bit.
    This is a true classical simulation and NOT hardware RNG, but shows the quantum idea.
    """
    # generate n_bits bernoulli(0.5) samples using numpy random
    arr = np.random.randint(0, 2, size=n_bits).astype(int).tolist()
    return arr

def bits_to_int(bits):
    """Convert list of bits (0/1), LSB-first, into integer."""
    val = 0
    for i, b in enumerate(bits):
        val |= (b & 1) << i
    return val

def format_output(bits, out_format='bin'):
    if out_format == 'bin':
        return ''.join(str(b) for b in bits[::-1])  # return MSB->LSB string
    elif out_format == 'hex':
        v = bits_to_int(bits)
        width = (len(bits) + 3) // 4
        return format(v, '0{}x'.format(width))
    elif out_format == 'dec':
        return str(bits_to_int(bits))
    else:
        return ''.join(str(b) for b in bits[::-1])

def main():
    parser = argparse.ArgumentParser(description='Quantum Random Number Generator demo')
    parser.add_argument('--bits', type=int, default=16, help='number of random bits to generate')
    parser.add_argument('--format', type=str, choices=['bin','hex','dec'], default='bin', help='output format')
    parser.add_argument('--out', type=str, default='', help='output filename (json). If empty, prints to stdout.')
    args = parser.parse_args()

    n = args.bits
    if HAVE_QISKIT:
        try:
            bits = generate_bits_qiskit(n)
            backend_used = 'qiskit_aer'
        except Exception as e:
            # fallback to numpy
            bits = generate_bits_numpy(n)
            backend_used = 'numpy_fallback'
    else:
        bits = generate_bits_numpy(n)
        backend_used = 'numpy_fallback'

    output = {
        'bits': bits,
        'format': args.format,
        'value': format_output(bits, args.format),
        'backend': backend_used,
        'n_bits': n
    }

    if args.out:
        with open(args.out, 'w') as f:
            json.dump(output, f, indent=2)
        print(f"Saved output to {args.out}")
    else:
        print(json.dumps(output, indent=2))

if __name__ == '__main__':
    main()
