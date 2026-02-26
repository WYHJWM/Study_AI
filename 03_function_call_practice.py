"""
Function Call 实践练习

这里提供一些练习题，你可以尝试完成它们
"""

# ========== 练习 1: 创建一个计算器函数 ==========
# TODO: 创建一个函数 calculate，接受两个数字和一个操作符（+、-、*、/）
# 根据操作符调用相应的计算并返回结果

def calculate(num1, num2, operator):
    """
    计算器函数
    参数：
        num1: 第一个数字
        num2: 第二个数字
        operator: 操作符 ('+', '-', '*', '/')
    返回：
        计算结果
    """
    # 你的代码写在这里
    if operator == '+':
        return num1 + num2
    elif operator == '-':
        return num1 - num2
    elif operator == '*':
        return num1 * num2
    elif operator == '/':
        if num2 != 0:
            return num1 / num2
        else:
            return "错误：除数不能为0"
    else:
        return "错误：不支持的操作符"


# ========== 练习 2: 创建一个格式化打印函数 ==========
# TODO: 创建一个函数 format_print，接受任意数量的关键字参数
# 并以美观的格式打印出来

def format_print(**kwargs):
    """
    格式化打印函数
    参数：
        **kwargs: 任意关键字参数
    """
    # 你的代码写在这里
    print("=" * 40)
    for key, value in kwargs.items():
        print(f"{key:15}: {value}")
    print("=" * 40)


# ========== 练习 3: 创建一个列表处理函数 ==========
# TODO: 创建一个函数 process_list，接受一个列表和一个处理函数
# 对列表中的每个元素应用处理函数，返回新列表

def process_list(lst, func):
    """
    列表处理函数
    参数：
        lst: 要处理的列表
        func: 处理函数
    返回：
        处理后的新列表
    """
    # 你的代码写在这里
    return [func(item) for item in lst]


# ========== 测试你的函数 ==========
if __name__ == "__main__":
    print("=" * 50)
    print("Function Call 实践练习")
    print("=" * 50)
    
    # 测试练习 1
    print("\n【练习 1】计算器函数测试：")
    print(f"10 + 5 = {calculate(10, 5, '+')}")
    print(f"10 - 5 = {calculate(10, 5, '-')}")
    print(f"10 * 5 = {calculate(10, 5, '*')}")
    print(f"10 / 5 = {calculate(10, 5, '/')}")
    print(f"10 / 0 = {calculate(10, 0, '/')}")
    
    # 测试练习 2
    print("\n【练习 2】格式化打印函数测试：")
    format_print(name="张三", age=25, city="北京", job="工程师")
    
    # 测试练习 3
    print("\n【练习 3】列表处理函数测试：")
    numbers = [1, 2, 3, 4, 5]
    doubled = process_list(numbers, lambda x: x * 2)
    print(f"原列表：{numbers}")
    print(f"翻倍后：{doubled}")
    
    # 使用自定义函数
    def add_10(x):
        return x + 10
    
    added = process_list(numbers, add_10)
    print(f"加10后：{added}")
