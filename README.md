\# Microprocessor Homeworks



University coursework for the \*\*Microprocessors\*\* course at the University of Ioannina.



The repository contains implementations related to logic-circuit simulation, signal probabilities, switching activity, Monte Carlo simulation, circuit parsing, and processing-order calculation.



\## Structure



```text

microprocessor-homeworks/

├── HW1/

├── HW2/

├── HW3/

└── HW4/

```



\## HW1 — Switching Activity



Includes exercises on:



\* Monte Carlo estimation of π

\* Monte Carlo switching activity of a 4-input OR gate

\* Signal probabilities for logic gates

\* Switching activity calculations



Main files:



```text

MCpi.m

MCOR4.m

signalprobs.m

```



The exercises are implemented in MATLAB/Octave.



\---



\## HW2 — Logic Circuit Simulation



Implements the circuit:



```text

e = a AND b

f = NOT c

d = e AND f

```



The implementation includes:



\* truth-table verification

\* signal-probability calculations

\* switching-activity calculations

\* Monte Carlo simulation for different workload sizes



Main file:



```text

askisi2.m

```



The Monte Carlo experiment is executed for workload sizes:



```text

N = 10, 100, 4215

```



A plot of the switching activity results is also generated.



\---



\## HW3 — Circuit Model and File Parsing



This homework extends the circuit simulator step by step.



\### Exercise 3.1



`testbench1.py`



Implements a logic circuit directly in memory and executes a basic testbench.



\### Exercise 3.2



`testbench2.py`



Loads the circuit description from `test.txt` and supports circuit inputs defined through `top\_inputs`.



\### Exercise 3.3



`testbench3.py`



Extends the simulator by determining the correct processing order of the logic elements before simulation.



Circuit description:



```text

top\_inputs a b c

AND e a b

NOT f c

AND d e f

```



\---



\## HW4 — Stress-Test Generation



Only \*\*Exercise 4.1\*\* is implemented in this repository.



The implementation:



\* loads the provided logic circuit from `test1.txt`

\* generates random workloads of length `L = 2`

\* evaluates 2000 random individuals

\* calculates the number of signal transitions produced by each workload

\* displays a plot of the score for each individual



Main files:



```text

testbench4.py

test1.txt

```



Exercises \*\*4.2, 4.3 and 4.4\*\*, which require a genetic algorithm, are \*\*not implemented\*\*.



\### Dependencies



HW4 requires:



```bash

pip install numpy matplotlib

```



Run with:



```bash

python testbench4.py

```



\## Languages and Tools



\* Python

\* MATLAB / GNU Octave

\* NumPy

\* Matplotlib



