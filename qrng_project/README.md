# ⚛️ Quantum Random Number Generator (QRNG)

A Quantum Random Number Generator built using **Python + Qiskit** that leverages the principles of quantum mechanics (superposition + measurement) to generate true random numbers.

---

## ✅ Features
- Quantum circuit–based number generation
- Uses **Qiskit AerSimulator**
- Histogram-based randomness visualization
- Lightweight Python implementation
- Beginner-friendly & well-structured

---

## 🧠 How It Works
1. A qubit is placed into a **superposition state** using a Hadamard (H) gate.
2. When measured, the qubit collapses into 0 or 1 at random.
3. Multiple qubits → binary number → converted to decimal.
4. Result is shown + plotted for visualization.

---

## 📦 Project Structure
```
qrng_project/
│
├── qrng.py                 # main generator script
├── requirements.txt        # dependencies
├── README.md               # documentation
└── output/
    └── random_distribution.png   # graph output
```

---

## 🚀 Getting Started

### ✅ 1) Create virtual environment (optional)
```bash
python -m venv venv
```

### ✅ 2) Install requirements
```bash
pip install -r requirements.txt
```

### ✅ 3) Run program
```bash
python qrng.py
```

---

## ✅ Output Example

```
Random number generated: 153
```

Histogram saved in:
```
output/random_distribution.png
```

---

## 📸 Output Demo
> Shows probability distribution of measured quantum states.

---

## 🔧 Tech Stack
- Python
- Qiskit
- Qiskit-Aer
- Matplotlib

---

## 🧩 Future Enhancements
- ✅ Web Dashboard (Flask)
- ✅ REST API
- ✅ Store results in DB / CSV
- ✅ Batch quantum randomness
- ✅ NIST randomness tests
- ✅ Entropy analyzer

---

## 🤝 Contribute
Pull requests and issues are welcome!

---

## 🧑‍💻 Author
**Akshay**

---

## 📜 License
MIT

---

# 🔗 Stay Connected
If you would like to collaborate or learn more about quantum tech, feel free to connect!

