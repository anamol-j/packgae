"""
FastMath: Fast mathematical operations using C++ extensions
"""

try:
    from . import fastmath as _fastmath
    
    def add(a, b):
        """Add two numbers using C++ extension"""
        return _fastmath.add(a, b)
    
    def multiply(a, b):
        """Multiply two numbers using C++ extension"""
        return _fastmath.multiply(a, b)
    
    def power(a, b):
        """Raise a to the power of b using C++ extension"""
        return _fastmath.power(a, b)
    
    __version__ = "0.1.0"
    __all__ = ["add", "multiply", "power"]
    
except ImportError:
    raise ImportError("FastMath C++ extension failed to load. Make sure to install the package with: pip install -e .")
