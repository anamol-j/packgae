#!/usr/bin/env python
"""Setup script for FastMath package with C++ extension"""

from setuptools import setup, Extension
import sys

# Define the C++ extension
ext_modules = [
    Extension(
        'fastmath.fastmath',  # Name of the extension
        sources=['src/fastmath.cpp'],  # C++ source file
    )
]

# Read the README file
with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="fastmath",
    version="0.1.0",
    author="Your Name",
    author_email="your.email@example.com",
    description="Fast mathematical operations using C++ extensions",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/fastmath",
    packages=["fastmath"],
    ext_modules=ext_modules,
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
)
