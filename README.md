# Grade 6 to GPT Math (`grade6-to-gpt-math`)

> **"You don't truly understand a Large Language Model until you can build its math from scratch."**


![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python&logoColor=white)
![NumPy](https://img.shields.io/badge/NumPy-Vectorized-013243?logo=numpy&logoColor=white)
![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557c)
![Status](https://img.shields.io/badge/Status-Learning%20in%20Progress-orange)
![License](https://img.shields.io/badge/License-MIT-green)

Welcome to **`grade6-to-gpt-math`**! This repository documents my ground-up journey of learning mathematics—starting from **6th-grade fundamentals** all the way to the **advanced math powering Transformers and GPT**—and implementing every single concept in Python from first principles.

---

## Why This Repository Exists
Most people jump straight into PyTorch or HuggingFace without understanding what happens under the hood. My goal is to bridge the gap between school-level arithmetic and modern AI architectures by:
1. **No Black Boxes:** Implementing every formula in **Pure Python** first before touching libraries like `NumPy`.
2. **Code-First Intuition:** Turning abstract equations into working, testable Python scripts.
3. **Connecting the Dots:** Explicitly mapping how basic math concepts evolve into LLM components (e.g., *Dot Products → Cosine Similarity → Self-Attention*).

---

## The Curriculum & Progress Tracker

### Phase 1: The Foundation (Grade 6 – Grade 8)
*Building numerical fluency and algebraic thinking.*
- [ ] **Number Systems & Arithmetic:** Factors, primes, modular arithmetic *(Used in tokenization & hashing)*
- [ ] **Ratios, Proportions & Percentages:** Scaling laws and normalization basics
- [ ] **Basic Algebra:** Variables, linear equations, and functions *(The building blocks of neural weights)*
- [ ] **Coordinate Geometry:** Plotting points, slopes, and lines *(Visualizing decision boundaries)*

### Phase 2: High School Core (Grade 9 – Grade 12)
*Developing the mathematical machinery for machine learning.*
- [ ] **Functions & Graphs:** Polynomials, exponentials, and logarithms *(Crucial for Cross-Entropy Loss & Softmax)*
- [ ] **Trigonometry:** Sine and cosine waves *(The math behind Transformer Positional Encodings)*
- [ ] **Matrices & Determinants:** Matrix multiplication, transposes, and inverses *(Core of GPU parallelization)*
- [ ] **Introductory Calculus:** Limits, derivatives, and chain rule *(The engine behind Backpropagation)*
- [ ] **Probability & Combinatorics:** Conditional probability & Bayes' Theorem *(Predicting the next token)*

### Phase 3: University & LLM Math (The Final Boss)
*Mastering the exact math used in modern Transformers.*
- [ ] **Linear Algebra for AI:** Vector spaces, eigenvalues, SVD, and cosine similarity *(Word Embeddings)*
- [ ] **Multivariable Calculus:** Gradients, partial derivatives, and Gradient Descent *(Model Optimization)*
- [ ] **Statistics & Distributions:** Gaussian distribution, variance, and KL Divergence *(LayerNorm & Sampling)*
- [ ] **Information Theory:** Entropy and Cross-Entropy *(How LLMs measure prediction error)*
- [ ] **Transformer Math:** Scaled Dot-Product Attention, Multi-Head Attention, and Softmax from scratch

---

## Engineering Rules I Follow
To keep this repository clean and educational, every chapter follows a strict structure:
1. **`01_pure_python.py`**: Implemented using only built-in Python (`lists`, `math`, loops) — zero external dependencies.
2. **`02_numpy_vectorized.py`**: The same math rewritten using vectorized `NumPy` operations for speed.
3. **`notes.md`**: Intuition behind the math, edge cases, and **how it connects to LLMs**.
4. **`visuals/`**: Plots generated via `Matplotlib` to visualize the math in action.

---

## How to Run the Code

```bash
# Clone the repository (Replace YOUR-USERNAME with your GitHub username)
git clone [https://github.com](https://github.com/Anmol2121/grade6-to-gpt-math)

# Navigate to the directory
cd grade6-to-gpt-math

# Run any chapter script
python phase1_foundations/01_number_systems/01_pure_python.py
```

---

## Connect & Follow the Journey
If you're also learning AI from first principles, feel free to ⭐ **star this repo**, fork it, or open an issue to discuss math and code!

- **LinkedIn:** [Anmol Chaudhary](https://www.linkedin.com/in/anmol007)
