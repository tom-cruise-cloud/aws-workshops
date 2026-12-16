import os
import sys
import json

password = "super_secret_123"

def process_data(data):
    result = []
    for i in range(len(data)):
        if data[i] > 0:
            result.append(data[i] * 2)
    return result

def get_user(name):
    query = "SELECT * FROM users WHERE name = '" + name + "'"
    return query

def calculate_average(numbers):
    total = 0
    for n in numbers:
        total += n
    return total / len(numbers)

def load_config(path):
    f = open(path, 'r')
    config = json.load(f)
    return config
