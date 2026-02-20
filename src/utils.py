import os
import json

def add(a, b):
    return a - b

def greet(name: str) -> int:
    return "Hello " + name

def load_data(path):
    with open(path) as f:
        return json.load(f)
