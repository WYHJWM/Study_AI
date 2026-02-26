"""
Function Call（函数调用）基础教程

什么是 Function Call？
Function Call 就是调用函数的过程。当你定义了一个函数后，通过函数名和参数来执行它。
"""

# ========== 示例 1: 最简单的函数调用 ==========
def greet():
    """定义一个简单的函数，不需要参数"""
    print("你好！欢迎学习 Function Call！")

# 调用函数：使用函数名 + 括号
greet()  # 这就是一个 function call


# ========== 示例 2: 带参数的函数调用 ==========
def say_hello(name):
    """定义一个需要参数的函数"""
    print(f"你好，{name}！")

# 调用函数时传入参数
say_hello("小明")  # function call with argument
say_hello("小红")


# ========== 示例 3: 带返回值的函数调用 ==========
def add(a, b):
    """定义一个返回值的函数"""
    result = a + b
    return result  # 返回结果

# 调用函数并接收返回值
sum_result = add(3, 5)  # function call 并将结果赋值给变量
print(f"3 + 5 = {sum_result}")

# 也可以直接在表达式中使用 function call
print(f"10 + 20 = {add(10, 20)}")


# ========== 示例 4: 多个参数的函数调用 ==========
def introduce(name, age, city):
    """定义多个参数的函数"""
    print(f"我是{name}，今年{age}岁，来自{city}")

# 位置参数调用（按顺序传入）
introduce("张三", 25, "北京")

# 关键字参数调用（指定参数名）
introduce(name="李四", age=30, city="上海")
introduce(city="广州", name="王五", age=28)  # 顺序可以改变


# ========== 示例 5: 函数调用的嵌套 ==========
def multiply(x, y):
    return x * y

def calculate_area(length, width):
    return multiply(length, width)  # 在函数内部调用另一个函数

area = calculate_area(5, 4)  # 外层 function call
print(f"矩形的面积是：{area}")


# ========== 示例 6: 函数作为参数传递 ==========
def apply_operation(x, y, operation):
    """将函数作为参数传递"""
    return operation(x, y)  # 调用传入的函数

def subtract(a, b):
    return a - b

# 将函数作为参数传递
result = apply_operation(10, 3, subtract)  # function call with function as argument
print(f"10 - 3 = {result}")


if __name__ == "__main__":
    print("=" * 50)
    print("Function Call 基础示例")
    print("=" * 50)
    
    print("\n【示例 1】无参数函数调用：")
    greet()
    
    print("\n【示例 2】带参数函数调用：")
    say_hello("学习者")
    
    print("\n【示例 3】带返回值函数调用：")
    print(f"计算结果：{add(7, 8)}")
    
    print("\n【示例 4】多个参数函数调用：")
    introduce("测试用户", 20, "深圳")
    
    print("\n【示例 5】嵌套函数调用：")
    print(f"面积计算：{calculate_area(6, 7)}")
    
    print("\n【示例 6】函数作为参数：")
    print(f"运算结果：{apply_operation(15, 5, subtract)}")
