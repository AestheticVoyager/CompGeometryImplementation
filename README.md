# Computational Geometry & Graph Algorithms Repository

A collection of efficient algorithms for computational geometry, number theory, and graph theory, implemented in Python and C.

## Table of Contents
- [Algorithms](#algorithms)
- [Installation](#installation)
- [Usage](#usage)
- [Implementation Details](#implementation-details)
- [Examples](#examples)
- [Testing](#testing)
- [Requirements](#requirements)
- [License](#license)

## Algorithms

### 1. Sweep Line Algorithm (Python)
**Purpose**: Efficiently find all intersections between line segments in O((n + k) log n) time.

**Features**:
- Detects intersections between line segments
- Handles vertical, horizontal, and diagonal segments
- Properly manages overlapping and colinear segments
- Returns intersection points with segment indices

### 2. Modular Multiplicative Inverse (Python)
**Purpose**: Calculate modular inverses using multiple mathematical approaches.

**Features**:
- Extended Euclidean Algorithm (always works when inverse exists)
- Fermat's Little Theorem (for prime modulus)
- Euler's Theorem (for any modulus)
- Comprehensive error handling and verification

### 3. Kosaraju's Algorithm (C)
**Purpose**: Find strongly connected components in directed graphs in O(V + E) time.

**Features**:
- Efficient memory management
- Clear component labeling
- Proper graph transpose implementation
- Visual output of SCCs

## Installation

### Prerequisites
- Python 3.6 or higher
- GCC compiler (for C code)
- macOS/Linux/Unix system

### Setup
```bash
# Clone the repository
git clone <repository-url>
cd computational-algorithms

# For Python files
# No additional installation required

# For C file compilation
gcc -o kosaraju kosaraju.c
```

## Usage

### Sweep Line Algorithm
```python
from sweep_line import SweepLine

segments = [
    ((0, 0), (4, 4)),
    ((0, 4), (4, 0)),
    ((2, 0), (2, 4))
]

intersections = SweepLine.find_intersections(segments)
for i, j, (x, y) in intersections:
    print(f"Segments {i} and {j} intersect at ({x:.2f}, {y:.2f})")
```

### Modular Multiplicative Inverse
```python
from mod_inverse import mod_inverse

# Using Extended Euclidean Algorithm (default)
inv = mod_inverse(3, 11)  # Returns 4 (3*4 ≡ 1 mod 11)

# Using Fermat's theorem (only for prime modulus)
inv = mod_inverse(3, 11, method='fermat')

# Using Euler's theorem
inv = mod_inverse(3, 11, method='euler')

# Solving linear congruence: 7x ≡ 3 (mod 13)
a, b, m = 7, 3, 13
a_inv = mod_inverse(a, m)
x = (b * a_inv) % m  # Solution: x ≡ 6 (mod 13)
```

### Kosaraju's Algorithm
```bash
# Compile (if not already compiled)
gcc -o kosaraju kosaraju.c

# Run
./kosaraju
```

## Implementation Details

### Sweep Line Algorithm
- **Time Complexity**: O((n + k) log n) where n = number of segments, k = number of intersections
- **Space Complexity**: O(n)
- **Key Components**:
  - Event-driven approach (left/right endpoints)
  - Status tree of active segments
  - Proper handling of vertical segments
  - Tolerance for floating-point precision

### Modular Multiplicative Inverse
- **Extended Euclidean Algorithm**: Most efficient, works when gcd(a, m) = 1
- **Fermat's Theorem**: Requires prime modulus, uses modular exponentiation
- **Euler's Theorem**: Works for any coprime a and m, requires φ(m) calculation
- **Error Handling**: Validates inputs and existence of inverses

### Kosaraju's Algorithm
- **Time Complexity**: O(V + E)
- **Space Complexity**: O(V + E)
- **Two-Pass DFS Approach**:
  1. First pass: Fill order stack with finishing times
  2. Second pass: Process transpose graph in stack order
- **Memory Management**: Proper allocation and deallocation

## Examples

### Example 1: Line Segment Intersections
```python
# Create a grid of segments
segments = [
    ((0, 0), (5, 5)),  # Diagonal
    ((0, 5), (5, 0)),  # Other diagonal
    ((0, 2), (5, 2)),  # Horizontal
    ((2, 0), (2, 5)),  # Vertical
]

# Find intersections
intersections = SweepLine.find_intersections(segments)
# Returns 4 intersections forming a grid
```

### Example 2: Cryptographic Application
```python
# Find inverse for RSA-like computation
p, q = 61, 53  # Two primes
n = p * q
phi = (p-1) * (q-1)
e = 17  # Public exponent

# Find private key d: d ≡ e⁻¹ (mod φ(n))
d = mod_inverse(e, phi)
# d = 2753
```

### Example 3: Graph Analysis
The included Kosaraju example finds SCCs in this graph:
```
0 → 1 → 2 → 0 (cycle)
2 → 3 → 4 → 5 → 3 (cycle)
6 → 5, 7
7 → 6 (cycle)
```

Output shows 4 strongly connected components.

## Testing

### Python Tests
```bash
# Run sweep line tests
python3 sweep_line.py

# Run modular inverse tests
python3 mod_inverse.py
```

### C Tests
```bash
# Compile and run
gcc -o kosaraju kosaraju.c
./kosaraju
```

## Requirements

### Python Files
- Python 3.6+
- Standard library only (no external dependencies)

### C File
- GCC or compatible C compiler
- Standard C library

### System
- macOS (tested), Linux, or Unix-like systems
- For Windows: Use WSL, Cygwin, or MinGW for C compilation

## Algorithm Background

### Sweep Line Algorithm
Based on computational geometry principles, the sweep line algorithm maintains an ordered set of segments as a vertical line sweeps across the plane. Events occur at segment endpoints and intersections.

### Modular Multiplicative Inverse
Crucial in cryptography (RSA, ECC), computer algebra, and solving linear congruences. The inverse of a modulo m exists iff gcd(a, m) = 1.

### Kosaraju's Algorithm
A two-pass depth-first search algorithm for finding strongly connected components in directed graphs, discovered by S. Rao Kosaraju in 1978.

## Troubleshooting

### Common Issues
1. **Python version issues**: Ensure Python 3.6+ is installed
2. **Compilation errors**: Check GCC installation with `gcc --version`
3. **Floating-point precision**: The sweep line uses tolerance ε = 1e-9
4. **Memory issues**: Kosaraju's algorithm includes proper deallocation

### Debugging
- Enable verbose output in test cases
- Check input validation messages
- Verify output against known examples

## Contributing

Contributions are welcome! Please:
1. Fork the repository
2. Create a feature branch
3. Add tests for new features
4. Submit a pull request

## License

MIT License

Copyright (c) 2024 Computational Algorithms Repository

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.


## Performance Notes

- **Sweep Line**: Optimal for moderate numbers of segments. For very large n, consider randomized algorithms.
- **Modular Inverse**: Extended Euclidean is O(log min(a, m)), most efficient for cryptographic applications.
- **Kosaraju**: Linear time, suitable for large sparse graphs.

