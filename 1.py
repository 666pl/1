import tools
import history
"""记账本：只负责保存、读取、清空计算记录，不做输入/输出。"""

records = []


def record(expr, result):
    records.append(f"{expr} = {result}")


def get_all():
    return records


def clear():
    records.clear()

OPS = {
    "1": ("+", tools.add),
    "2": ("-", tools.subtract),
    "3": ("*", tools.multiply),
    "4": ("/", tools.divide),
    "5": ("**", tools.power),
}

while True:
    print("===== 灵枢算力站 2.0 =====")
    print("1 加  2 减  3 乘  4 除  5 幂")
    print("6 查看历史  7 清空历史  0 退出")
    choice = input("请选择: ").strip()

    if choice in OPS:
        symbol, func = OPS[choice]
        a = int(input("第一个数: "))
        b = int(input("第二个数: "))
        result = func(a, b)
        expr = f"{a} {symbol} {b}"
        print(f"{expr} = {result}")
        history.record(expr, result)
    elif choice == "6":
        items = history.get_all()
        if not items:
            print("暂无记录")
        else:
            print("--- 计算历史 ---")
            for item in items:
                print(item)
    elif choice == "7":
        history.clear()
        print("历史已清空")
    elif choice == "0":
        print("已退出，再见")
        break
    else:
        print("输入有误，请重新选择")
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
