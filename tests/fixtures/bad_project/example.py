import os
import sys

def bad_function():
    x = eval("1+1")
    return x

def long_function():
    # Очень длинная функция (более 50 строк)
    a = 1
    b = 2
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    a += b; a += b; a += b; a += b; a += b
    return a

def no_docstring():
    pass

data = open("file.txt")  # Нет try
assert data is not None