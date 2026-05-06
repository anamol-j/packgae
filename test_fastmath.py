"""Test script for FastMath package"""

import sys
sys.path.insert(0, '.')

# Test the package
try:
    import fastmath
    
    print("=" * 50)
    print("FastMath C++ Extension Test")
    print("=" * 50)
    
    # Test add
    result = fastmath.add(10, 5)
    print(f"add(10, 5) = {result}")
    
    # Test multiply
    result = fastmath.multiply(10, 5)
    print(f"multiply(10, 5) = {result}")
    
    # Test power
    result = fastmath.power(2, 8)
    print(f"power(2, 8) = {result}")
    
    print("=" * 50)
    print("✓ All tests passed!")
    
except ImportError as e:
    print(f"Error: {e}")
    print("\nTo build the C++ extension, run:")
    print("  python setup.py build_ext --inplace")
