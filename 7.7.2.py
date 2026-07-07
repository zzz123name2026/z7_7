# 2. 函数与文件操作实践：数学计算器
import math
import os

HISTORY_FILE = "calc_history.txt"

# --- 1. 基础计算函数 ---
def calculate(num1, num2, operator):
    """执行加减乘除及幂运算"""
    if operator == "+":
        return num1 + num2
    elif operator == "-":
        return num1 - num2
    elif operator == "*":
        return num1 * num2
    elif operator == "/":
        if num2 == 0:
            return "错误：除数不能为0"
        return num1 / num2
    elif operator == "**":
        return num1 ** num2
    else:
        return "暂不支持该运算符"

# --- 2. 开方运算函数 ---
def calculate_sqrt(num):
    """执行开方运算"""
    if num < 0:
        return "错误：负数不能进行实数开方"
    return math.sqrt(num)

# --- 3. 保存历史记录函数 ---
def save_history(record):
    """将计算记录追加到文本文件中"""
    try:
        with open(HISTORY_FILE, "a", encoding="utf-8") as f:
            f.write(record + "\n")
    except Exception as e:
        print(f"保存历史记录失败: {e}")

# --- 4. 读取历史记录函数 ---
def load_history():
    """从文本文件中读取并打印历史记录"""
    if not os.path.exists(HISTORY_FILE):
        print("暂无历史记录。")
        return

    print("\n===== 历史计算记录 =====")
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as f:
            records = f.readlines()
            if not records:
                print("暂无历史记录。")
            else:
                for i, record in enumerate(records, 1):
                    print(f"{i}. {record.strip()}")
    except Exception as e:
        print(f"读取历史记录失败: {e}")

# --- 5. 获取用户安全输入函数 ---
def get_safe_float(prompt):
    """使用异常处理机制获取用户输入的数字"""
    while True:
        try:
            return float(input(prompt).strip())
        except ValueError:
            print("输入无效，请输入合法的数字")

# --- 6. 主程序入口函数 ---
def main():
    print("开始使用数学计算器")
    while True:
        print("\n===== 计算器菜单 =====")
        print("1. 基础运算 (+, -, *, /, **)")
        print("2. 开方运算 (√)")
        print("3. 查看历史记录")
        print("4. 退出")
        choice = input("请选择操作 (1-4): ").strip()

        if choice == "1":
            num1 = get_safe_float("请输入第一个数字: ")
            op = input("请输入运算符 (+, -, *, /, **): ").strip()
            num2 = get_safe_float("请输入第二个数字: ")
            result = calculate(num1, num2, op)
            record = f"{num1} {op} {num2} = {result}"
            print(f"计算结果:{record}")
            save_history(record)

        elif choice == "2":
            num = get_safe_float("请输入要开方的数字: ")
            result = calculate_sqrt(num)
            record = f"√{num} = {result}"
            print(f"计算结果: {record}")
            save_history(record)

        elif choice == "3":
            load_history()

        elif choice == "4":
            print("感谢使用，再见！")
            break

        else:
            print("无效输入，请重新选择！")

# 运行计算器
if __name__ == "__main__":main()