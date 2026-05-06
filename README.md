# FastMath

Fast mathematical operations using C++ extensions for Python.

## Features

- **add(a, b)** - Add two numbers
- **multiply(a, b)** - Multiply two numbers  
- **power(a, b)** - Raise a to the power of b

## Installation

### Option 1: Install from source
```bash
git clone https://github.com/yourusername/fastmath.git
cd fastmath
pip install -e .
```

### Option 2: Install directly from GitHub
```bash
pip install git+https://github.com/yourusername/fastmath.git
```

## Usage

```python
import fastmath

# Add two numbers
result = fastmath.add(10, 5)
print(result)  # Output: 15.0

# Multiply two numbers
result = fastmath.multiply(10, 5)
print(result)  # Output: 50.0

# Power operation
result = fastmath.power(2, 8)
print(result)  # Output: 256.0
```

## Requirements

- Python 3.8 or higher
- C++ compiler (GCC on Linux/macOS, MSVC on Windows)
- setuptools

## Building from source

On Windows:
```bash
python setup.py build_ext --inplace
```

On Linux/macOS:
```bash
python setup.py build_ext --inplace
```

## License

MIT License
