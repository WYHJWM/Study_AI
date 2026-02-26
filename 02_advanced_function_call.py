"""
Function Call 进阶教程

展示更高级的函数调用技巧
"""

# ========== 示例 1: 默认参数 ==========
def power(base, exponent=2):
    """默认参数：如果不提供 exponent，默认使用 2"""
    return base ** exponent

print("默认参数示例：")
print(f"power(3) = {power(3)}")        # 使用默认值 exponent=2
print(f"power(3, 3) = {power(3, 3)}")  # 覆盖默认值


# ========== 示例 2: 可变参数 *args ==========
def sum_all(*numbers):
    """*args 允许传入任意数量的位置参数"""
    total = 0
    for num in numbers:
        total += num
    return total

print("\n可变参数 *args 示例：")
print(f"sum_all(1, 2, 3) = {sum_all(1, 2, 3)}")
print(f"sum_all(1, 2, 3, 4, 5) = {sum_all(1, 2, 3, 4, 5)}")


# ========== 示例 3: 关键字参数 **kwargs ==========
def print_info(**info):
    """**kwargs 允许传入任意数量的关键字参数"""
    for key, value in info.items():
        print(f"{key}: {value}")

print("\n关键字参数 **kwargs 示例：")
print_info(name="Alice", age=25, city="Beijing")
print_info(title="工程师", department="研发部")


# ========== 示例 4: Lambda 函数调用 ==========
# Lambda 是匿名函数，可以直接调用
square = lambda x: x ** 2
print("\nLambda 函数调用示例：")
print(f"square(5) = {square(5)}")

# Lambda 作为参数传递
numbers = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x ** 2, numbers))  # map 函数调用
print(f"平方列表：{squared}")


# ========== 示例 5: 递归函数调用 ==========
def factorial(n):
    """递归函数：函数调用自身"""
    if n <= 1:
        return 1
    else:
        return n * factorial(n - 1)  # 递归调用

print("\n递归函数调用示例：")
print(f"factorial(5) = {factorial(5)}")


# ========== 示例 6: 方法调用（对象的方法） ==========
class Calculator:
    """类中的方法调用"""
    def __init__(self, initial_value=0):
        self.value = initial_value
    
    def add(self, num):
        """实例方法"""
        self.value += num
        return self
    
    def multiply(self, num):
        """实例方法"""
        self.value *= num
        return self
    
    def get_value(self):
        return self.value

print("\n方法调用示例：")
calc = Calculator(10)
calc.add(5).multiply(2)  # 链式调用
print(f"计算结果：{calc.get_value()}")


# ========== 示例 7: 函数装饰器调用 ==========
def my_decorator(func):
    """装饰器函数"""
    def wrapper(*args, **kwargs):
        print(f"调用函数：{func.__name__}")
        result = func(*args, **kwargs)  # 调用原函数
        print(f"函数执行完成")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"你好，{name}！")

print("\n装饰器函数调用示例：")
say_hello("装饰器测试")  # 实际上调用的是 wrapper 函数


# ========== 示例 8: 函数调用栈 ==========
def level1():
    print("进入 level1")
    level2()
    print("离开 level1")

def level2():
    print("进入 level2")
    level3()
    print("离开 level2")

def level3():
    print("进入 level3")
    print("离开 level3")

print("\n函数调用栈示例：")
level1()  # 展示函数调用的嵌套层次


# ========== 示例 9: 条件函数调用 ==========
def operation_add(a, b):
    return a + b

def operation_subtract(a, b):
    return a - b

def operation_multiply(a, b):
    return a * b

operations = {
    'add': operation_add,
    'subtract': operation_subtract,
    'multiply': operation_multiply
}

print("\n条件函数调用示例：")
op = 'add'
result = operations[op](10, 5)  # 根据条件选择调用哪个函数
print(f"10 {op} 5 = {result}")


if __name__ == "__main__":
    print("=" * 50)
    print("Function Call 进阶示例")
    print("=" * 50)
