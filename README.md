# PDC Assignment 4 — Parallel Performance Analyzer

## Project Description

This project implements and analyzes parallel computing concepts using MPI and Python multiprocessing. It includes communication and collective operation programs for Questions 1 and 2, and a parallel performance analyzer for Question 3.

## Chosen Workload

**Option 1: Sum of n Numbers**

The selected workload calculates the sum of integers from 1 to n.

- **Serial implementation:** Uses Python's built-in `sum()` function.
- **Parallel implementation:** Uses Python's `multiprocessing` module to divide the input range into balanced, non-overlapping chunks. Each worker calculates a partial sum, and the results are combined.
- **Input sizes:** 10⁶, 10⁷, and 10⁸.
- **Process counts:** 1, 2, 4, and 8.
- **Repetitions:** 5 runs per configuration.
- **Timing method:** Median execution time is used for performance metrics.

## Project Structure

```text
PDC-A4-23F-0656/
│
├── mpi/
│   ├── 1A_chain.c
│   ├── 1B_ring.c
│   ├── 1C_all_to_all.c
│   ├── 2A_scatter_reduce.c
│   ├── 2B_prime_counter.c
│   └── 2C_matrix_vector.c
│
├── src/
│   ├── main.py
│   ├── metrics.py
│   └── plot.py
│
├── results/
│   ├── raw_timings.csv
│   └── metrics.csv
│
├── figures/
│   ├── execution_time.png
│   ├── speedup.png
│   ├── efficiency.png
│   ├── overhead.png
│   └── dashboard.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

## Machine Specifications

The following specifications describe the machine used for the performance experiments.

| Component | Specification |
|---|---|
| Processor | Intel(R) Core(TM) i5-8350U CPU @ 1.70GHz |
| Physical Cores | 4 |
| Logical Processors | 8 |
| Installed RAM | 7.85 GB |
| Operating System | Microsoft Windows 11 Pro |
| OS Version | 10.0.26300 |

## Installation and Execution

### 1. Install Python Dependencies

Make sure Python 3.10 or later is installed.

```bash
python -m pip install -r requirements.txt
```

### 2. Run Question 3

Execute the following command from the project root directory:

```bash
python src/main.py
```

This single command:

1. Runs the serial and multiprocessing benchmarks.
2. Verifies the calculated sums.
3. Saves individual timing measurements to `results/raw_timings.csv`.
4. Calculates performance metrics using median execution times.
5. Saves the calculated metrics to `results/metrics.csv`.
6. Displays the performance metrics table.
7. Generates four individual plots and a combined dashboard in the `figures/` directory.

## Performance Results

The following results were obtained from the latest benchmark execution. Each configuration uses the median of five measurements.

| n | p | Ts (s) | Tp (s) | Speedup | Efficiency | Cost (s) | Overhead (s) | Serial Fraction |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1,000,000 | 1 | 0.04244 | 0.29514 | 0.144 | 0.144 | 0.29514 | 0.25270 | 1.000 |
| 1,000,000 | 2 | 0.04244 | 0.21986 | 0.193 | 0.097 | 0.43973 | 0.39728 | 9.361 |
| 1,000,000 | 4 | 0.04244 | 0.25952 | 0.164 | 0.041 | 1.03809 | 0.99565 | 7.820 |
| 1,000,000 | 8 | 0.04244 | 0.37768 | 0.112 | 0.014 | 3.02141 | 2.97897 | 10.027 |
| 10,000,000 | 1 | 0.61286 | 0.57509 | 1.066 | 1.066 | 0.57509 | -0.03778 | 1.000 |
| 10,000,000 | 2 | 0.61286 | 0.35897 | 1.707 | 0.854 | 0.71794 | 0.10508 | 0.171 |
| 10,000,000 | 4 | 0.61286 | 0.35570 | 1.723 | 0.431 | 1.42280 | 0.80994 | 0.441 |
| 10,000,000 | 8 | 0.61286 | 0.49523 | 1.238 | 0.155 | 3.96184 | 3.34898 | 0.781 |
| 100,000,000 | 1 | 2.60030 | 2.93522 | 0.886 | 0.886 | 2.93522 | 0.33491 | 1.000 |
| 100,000,000 | 2 | 2.60030 | 1.70962 | 1.521 | 0.760 | 3.41923 | 0.81893 | 0.315 |
| 100,000,000 | 4 | 2.60030 | 1.26872 | 2.050 | 0.512 | 5.07487 | 2.47456 | 0.317 |
| 100,000,000 | 8 | 2.60030 | 1.30944 | 1.986 | 0.248 | 10.47555 | 7.87525 | 0.433 |

**Metric formulas**

- Speedup: S = Ts / Tp
- Efficiency: E = S / p
- Cost: C = p × Tp
- Total Overhead: To = p × Tp − Ts
- Serial Fraction: f = (1/S − 1/p) / (1 − 1/p), for p greater than 1.

Here, Ts represents serial execution time, Tp represents parallel execution time, and p represents the number of worker processes. The p = 1 configuration uses one multiprocessing worker and is not the separate serial implementation.

## Performance Visualizations

### 1. Execution Time vs. Number of Processes

![Execution Time vs Processes](figures/execution_time.png)

### 2. Speedup vs. Number of Processes

![Speedup vs Processes](figures/speedup.png)

### 3. Efficiency vs. Number of Processes

![Efficiency vs Processes](figures/efficiency.png)

### 4. Total Overhead vs. Number of Processes

![Total Overhead vs Processes](figures/overhead.png)

### Combined Performance Dashboard

![Performance Dashboard](figures/dashboard.png)

## Performance Analysis

The experimental results show that parallel performance depends on the input size and the number of worker processes. Increasing the number of processes does not always improve execution time because multiprocessing introduces additional overhead, including process creation, scheduling, task distribution, and communication between processes.

For the input size of 1,000,000, the serial implementation performs significantly better than all multiprocessing configurations. The best parallel execution time is 0.21986 seconds with two processes, while the serial execution time is only 0.04244 seconds. The speedup values remain below 1, and efficiency is very low. This indicates that the workload is too small to compensate for multiprocessing overhead. Creating and managing worker processes takes more time than the parallel computation saves.

For 10,000,000 numbers, parallel execution becomes more beneficial. The two-process configuration achieves a speedup of 1.707, while four processes achieve a slightly higher speedup of 1.723. The four-process configuration has the best execution time of 0.35570 seconds. However, increasing the process count to eight reduces the speedup to 1.238. This suggests that additional processes introduce scheduling and management costs that outweigh their computational benefit.

The largest input, 100,000,000, demonstrates the strongest parallel performance. Four processes achieve the highest measured speedup of 2.050, reducing execution time from 2.60030 seconds to 1.26872 seconds. Eight processes achieve a speedup of 1.986, which is slightly lower than the four-process result. Although eight processes provide more workers, the additional overhead prevents further improvement. Efficiency also decreases from 0.512 with four processes to 0.248 with eight processes.

The overhead results support these observations. For smaller inputs, multiprocessing overhead is considerably larger than the useful computational work. For larger inputs, the workload is sufficient to benefit from parallel execution, although overhead continues to increase as more processes are introduced. The negative overhead observed for the 10,000,000 input with one worker is due to the measured multiprocessing execution being slightly faster than the separate serial measurement. This small difference can result from timing variation and should not be interpreted as genuine parallel acceleration.

The measured speedup curves remain below ideal linear speedup, showing that the program does not scale proportionally with the number of processes. The serial fraction values are calculated using Amdahl's Law. Values greater than 1 in configurations with speedup below 1 indicate that the simple Amdahl interpretation is not meaningful under substantial overhead and observed slowdown.

Overall, the experiment demonstrates that parallel processing is most beneficial for sufficiently large workloads. Four processes provide the best observed performance for the largest input on the tested machine. Increasing the number of processes beyond this point does not guarantee better performance because process-management overhead and available hardware resources limit scalability.

## Conclusion

The experiment demonstrates the impact of workload size and process count on parallel performance. Multiprocessing is inefficient for smaller workloads but provides measurable improvements for larger inputs. The best observed speedup was 2.050 with four processes for 100,000,000 numbers. The results highlight the importance of balancing computational workload against parallelization overhead when designing efficient parallel programs.

