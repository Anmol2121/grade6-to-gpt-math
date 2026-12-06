# Grade 6 to GPT Math (`grade6-to-gpt-math`)

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square\&logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/NumPy-Vectorized-013243?style=flat-square&logo=numpy&logoColor=white](https://img.shields.io/badge/NumPy-Vectorized-013243?style=flat-square\&logo=numpy\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Matplotlib-Visualization-11557c?style=flat-square](https://img.shields.io/badge/Matplotlib-Visualization-11557c?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Learning%20in%20Progress-orange?style=flat-square](https://img.shields.io/badge/Status-Learning%20in%20Progress-orange?style=flat-square)" />
&#x20; \<img src="[https://img.shields.io/badge/License-MIT-green?style=flat-square](https://img.shields.io/badge/License-MIT-green?style=flat-square)" />
\</p>

\<p align="center">
&#x20; \<strong>From School Mathematics to the Mathematics Behind Large Language Models\</strong>
&#x20; \<br/>\<br/>
&#x20; \<em>"You don't truly understand a Large Language Model until you can build its math from scratch."\</em>
\</p>

---

## About This Repository

Welcome to **`grade6-to-gpt-math`**!

This repository documents my journey of learning mathematics from the fundamentals taught in Grade 6 to the advanced mathematics behind Transformers and GPT.

The idea is to understand mathematical concepts from first principles and implement them in Python before using high-level libraries.

### Why This Repository Exists

Most people jump straight into PyTorch or Hugging Face without understanding what happens under the hood. My goal is to bridge the gap between school-level mathematics and modern AI architectures through:

1. **No Black Boxes:** Implementing mathematical formulas in Pure Python before using NumPy.
2. **Code-First Intuition:** Turning mathematical equations into working, testable Python scripts.
3. **Connecting the Dots:** Understanding how basic mathematical concepts evolve into LLM components (e.g., Dot Products → Cosine Similarity → Self-Attention).

---

## The Curriculum & Progress Tracker

### Phase 1: The Foundation (Grade 6 – Grade 8)

*Building numerical fluency and algebraic thinking.*

| Topic                             | Concepts                               | Connection to AI        |
| :-------------------------------- | :------------------------------------- | :---------------------- |
| Number Systems & Arithmetic       | Factors, primes, modular arithmetic    | Tokenization & Hashing  |
| Ratios, Proportions & Percentages | Ratios, percentages, scaling           | Scaling & Normalization |
| Basic Algebra                     | Variables, linear equations, functions | Neural Network Weights  |
| Coordinate Geometry               | Points, slopes, lines                  | Decision Boundaries     |

### Phase 2: High School Core (Grade 9 – Grade 12)

*Developing the mathematical machinery for Machine Learning.*

| Topic                       | Concepts                                    | Connection to AI            |
| :-------------------------- | :------------------------------------------ | :-------------------------- |
| Functions & Graphs          | Polynomials, exponentials, logarithms       | Cross-Entropy & Softmax     |
| Trigonometry                | Sine and cosine waves                       | Positional Encodings        |
| Matrices & Determinants     | Matrix multiplication, transposes, inverses | Neural Network Computations |
| Introductory Calculus       | Limits, derivatives, chain rule             | Backpropagation             |
| Probability & Combinatorics | Conditional probability, Bayes' Theorem     | Probabilistic Prediction    |

### Phase 3: University & LLM Math

*Mastering the mathematics used in modern Transformers.*

| Topic                      | Concepts                                                    | Connection to AI / LLMs  |
| :------------------------- | :---------------------------------------------------------- | :----------------------- |
| Linear Algebra for AI      | Vector spaces, eigenvalues, SVD, cosine similarity          | Word Embeddings          |
| Multivariable Calculus     | Gradients, partial derivatives, Gradient Descent            | Model Optimization       |
| Statistics & Distributions | Gaussian distribution, variance, KL Divergence              | LayerNorm & Sampling     |
| Information Theory         | Entropy and Cross-Entropy                                   | Language Model Loss      |
| Transformer Math           | Scaled Dot-Product Attention, Multi-Head Attention, Softmax | Transformer Architecture |

---

## Engineering Rules

Every chapter follows the same structure:

| File / Directory         | Description                                                                                |
| :----------------------- | :----------------------------------------------------------------------------------------- |
| `01_pure_python.py`      | Implementation using Python built-ins (`lists`, `math`, loops) — no external dependencies. |
| `02_numpy_vectorized.py` | The same mathematics implemented using vectorized NumPy operations.                        |
| `notes.md`               | Mathematical intuition, formulas, edge cases, and connections to LLMs.                     |
| `visuals/`               | Plots and visualizations generated using Matplotlib.                                       |

### Implementation Approach

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/01-Pure%20Python-3776AB?style=flat-square&logo=python&logoColor=white](https://img.shields.io/badge/01-Pure%20Python-3776AB?style=flat-square\&logo=python\&logoColor=white)" />
&#x20; \&nbsp;→\&nbsp;
&#x20; \<img src="[https://img.shields.io/badge/02-NumPy-013243?style=flat-square&logo=numpy&logoColor=white](https://img.shields.io/badge/02-NumPy-013243?style=flat-square\&logo=numpy\&logoColor=white)" />
&#x20; \&nbsp;→\&nbsp;
&#x20; \<img src="[https://img.shields.io/badge/03-Understanding-64748B?style=flat-square](https://img.shields.io/badge/03-Understanding-64748B?style=flat-square)" />
\</p>

---

## From Basic Mathematics to GPT

```text
Basic Mathematics
       |
       v
     Algebra
       |
       v
     Vectors
       |
       v
   Dot Products
       |
       v
 Cosine Similarity
       |
       v
   Embeddings
       |
       v
 Self-Attention
       |
       v
Multi-Head Attention
       |
       v
  Transformers
       |
       v
      GPT
```

---

## Technology Stack

\<p align="center">
&#x20; \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg)" width="48" alt="Python" />
&#x20; \&nbsp;\&nbsp;\&nbsp;
&#x20; \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/numpy/numpy-original.svg)" width="48" alt="NumPy" />
&#x20; \&nbsp;\&nbsp;\&nbsp;
&#x20; \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/matplotlib/matplotlib-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/matplotlib/matplotlib-original.svg)" width="48" alt="Matplotlib" />
&#x20; \&nbsp;\&nbsp;\&nbsp;
&#x20; \<img src="[https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg](https://cdn.jsdelivr.net/gh/devicons/devicon/icons/jupyter/jupyter-original.svg)" width="48" alt="Jupyter" />
\</p>

| Technology       | Purpose                            |
| :--------------- | :--------------------------------- |
| Python           | Mathematical implementations       |
| NumPy            | Vectorized mathematical operations |
| Matplotlib       | Mathematical visualization         |
| Jupyter Notebook | Interactive experiments            |
| Git & GitHub     | Version control and documentation  |

---

## How to Run the Code

**1. Clone the repository**

```bash
git clone https://github.com/Anmol2121/grade6-to-gpt-math.git
```

**2. Navigate to the directory**

```bash
cd grade6-to-gpt-math
```

**3. Install dependencies**

```bash
pip install numpy matplotlib
```

**4. Run a chapter**

```bash
python phase1_foundations/01_number_systems/01_pure_python.py
```

---

## Learning Progress

| Phase   | Learning Area         |    Status   |
| :------ | :-------------------- | :---------: |
| Phase 1 | Grade 6 – Grade 8     | Not Started |
| Phase 2 | Grade 9 – Grade 12    | Not Started |
| Phase 3 | University & LLM Math | Not Started |

*Progress will be updated as each topic is completed and implemented.*

---

## Connect & Follow the Journey

If you're also learning AI from first principles, feel free to star this repository, fork it, or open an issue to discuss mathematics and code.

\<p align="left">   \<a href="[https://github.com/Anmol2121](https://github.com/Anmol2121)">     \<img src="[https://img.shields.io/badge/GitHub-Anmol2121-181717?style=flat-square&logo=github](https://img.shields.io/badge/GitHub-Anmol2121-181717?style=flat-square\&logo=github)" />   \</a>   \<a href="[https://www.linkedin.com/in/anmol007](https://www.linkedin.com/in/anmol007)">     \<img src="[https://img.shields.io/badge/LinkedIn-Anmol%20Chaudhary-0A66C2?style=flat-square&logo=linkedin](https://img.shields.io/badge/LinkedIn-Anmol%20Chaudhary-0A66C2?style=flat-square\&logo=linkedin)" />   \</a> \</p>

---

\<p align="center">
&#x20; \<sub>Grade 6 to GPT Math · Learning Mathematics from First Principles\</sub>
\</p>
