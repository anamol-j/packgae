#include <Python.h>

// C++ function: add two numbers
static PyObject* add(PyObject* self, PyObject* args) {
    double a, b;
    if (!PyArg_ParseTuple(args, "dd", &a, &b)) {
        return NULL;
    }
    return PyFloat_FromDouble(a + b);
}

// C++ function: multiply two numbers
static PyObject* multiply(PyObject* self, PyObject* args) {
    double a, b;
    if (!PyArg_ParseTuple(args, "dd", &a, &b)) {
        return NULL;
    }
    return PyFloat_FromDouble(a * b);
}

// C++ function: power (a^b)
static PyObject* power(PyObject* self, PyObject* args) {
    double a, b;
    if (!PyArg_ParseTuple(args, "dd", &a, &b)) {
        return NULL;
    }
    double result = 1.0;
    for (int i = 0; i < (int)b; i++) {
        result *= a;
    }
    return PyFloat_FromDouble(result);
}

// Method definitions
static PyMethodDef FastmathMethods[] = {
    {"add", add, METH_VARARGS, "Add two numbers"},
    {"multiply", multiply, METH_VARARGS, "Multiply two numbers"},
    {"power", power, METH_VARARGS, "Raise a to the power of b"},
    {NULL, NULL, 0, NULL}
};

// Module definition
static struct PyModuleDef fastmathmodule = {
    PyModuleDef_HEAD_INIT,
    "fastmath",
    "Fast math operations in C++",
    -1,
    FastmathMethods
};

// Module initialization
PyMODINIT_FUNC PyInit_fastmath(void) {
    return PyModule_Create(&fastmathmodule);
}
