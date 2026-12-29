import pandas as pd

# 模拟第一张表的数据（一班）
data1 = {
    "学号": [1, 2, 3],
    "姓名": ["张三", "李四", "王五"],
    "成绩": [85, 92, 78]
}

# 模拟第二张表的数据（二班）
data2 = {
    "学号": [4, 5, 6],
    "姓名": ["赵六", "钱七", "孙八"],
    "成绩": [88, 95, 81]
}

# 写入Excel，确保后缀是 .xlsx
pd.DataFrame(data1).to_excel("一班.xlsx", index=False)
pd.DataFrame(data2).to_excel("二班.xlsx", index=False)

print("✅ 生成成功！请去左侧项目栏查看 '一班.xlsx' 和 '二班.xlsx' 文件。")