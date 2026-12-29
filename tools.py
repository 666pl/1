"""工具箱：只放纯计算函数，不做输入/输出。"""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "除数不能为 0"
    return a / b


def power(a, b):
    return a ** b
