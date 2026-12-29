"""记账本：只负责保存、读取、清空计算记录，不做输入/输出。"""

records = []


def record(expr, result):
    records.append(f"{expr} = {result}")


def get_all():
    return records


def clear():
    records.clear()
