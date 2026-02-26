"""
大模型 Function Calling：模型层实现逻辑演示

目的：说清楚「模型层」只负责产出「要调用哪个函数 + 参数」，
     真正执行在应用层；用模拟的模型输出演示完整链路。
"""

import json
from typing import Any, Callable, Dict, List

# ==================== 1. 工具定义（和发给模型的 schema 一致）====================
# 模型层的「输入」里就包含这样的工具描述，模型据此决定调用谁、传什么参数

TOOLS_SCHEMA = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询指定城市的天气",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "城市名称"},
                    "unit": {"type": "string", "enum": ["celsius", "fahrenheit"], "description": "温度单位"},
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "compute",
            "description": "执行数学运算",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "数学表达式，如 1+2*3"},
                },
                "required": ["expression"],
            },
        },
    },
]

# ==================== 2. 应用层：真实可执行的函数 ====================

def get_weather(city: str, unit: str = "celsius") -> str:
    """应用层实现：查天气（这里用模拟）"""
    return f"[模拟] {city} 当前 15°{unit[0].upper()}，晴"

def compute(expression: str) -> str:
    """应用层实现：安全计算（这里仅做演示，实际要用安全方式）"""
    try:
        result = eval(expression)
        return str(result)
    except Exception as e:
        return f"计算错误: {e}"

# 名字 -> 可调用函数
APP_FUNCTIONS: Dict[str, Callable[..., Any]] = {
    "get_weather": get_weather,
    "compute": compute,
}

# ==================== 3. 模拟「模型层」输出 ====================
# 真实场景里，这是 API 返回的 message.tool_calls

def mock_model_output(user_message: str) -> List[Dict[str, Any]]:
    """
    模拟模型层行为：根据用户意图，返回要调用的工具名和参数。
    真实模型内部就是：输入 = messages + tools schema，输出 = tool_calls。
    """
    user_lower = user_message.strip().lower()
    tool_calls = []

    if "天气" in user_message or "weather" in user_lower:
        tool_calls.append({
            "name": "get_weather",
            "arguments": {"city": "北京", "unit": "celsius"},
        })
    if "算" in user_message or "计算" in user_message or "compute" in user_lower or "+" in user_message:
        # 简单从句子中抽数字和符号做演示
        tool_calls.append({
            "name": "compute",
            "arguments": {"expression": "1+2*3"},
        })

    # 若没有匹配到任何工具，就返回空列表（模型选择不调用工具）
    if not tool_calls:
        tool_calls.append({
            "name": "compute",
            "arguments": {"expression": "0"},
        })
    return tool_calls


def run_tool(name: str, arguments: Dict[str, Any]) -> Any:
    """应用层：根据模型层给出的 name + arguments 真正执行函数"""
    if name not in APP_FUNCTIONS:
        return f"未知工具: {name}"
    fn = APP_FUNCTIONS[name]
    return fn(**arguments)


# ==================== 4. 端到端：模型层输出 -> 应用层执行 ====================

def main():
    print("=" * 60)
    print("大模型 Function Calling：模型层 vs 应用层")
    print("=" * 60)
    print("\n【发给模型层的输入】")
    print("  - messages: 用户消息")
    print("  - tools: ", json.dumps(TOOLS_SCHEMA, ensure_ascii=False, indent=2)[:200] + "...")
    print()

    # 模拟用户说了一句话
    user_message = "北京今天天气怎么样？再帮我算一下 1+2*3"
    print("【用户】", user_message)
    print()

    # 模拟模型层：只负责产出 tool_calls（不执行任何代码）
    tool_calls = mock_model_output(user_message)
    print("【模型层输出】仅包含「要调用的工具 + 参数」：")
    for i, tc in enumerate(tool_calls, 1):
        print(f"  tool_call[{i}] name={tc['name']}, arguments={tc['arguments']}")
    print()

    # 应用层：根据 model 的 tool_calls 真正执行
    print("【应用层】根据上面的 tool_calls 执行真实函数：")
    for tc in tool_calls:
        name, args = tc["name"], tc["arguments"]
        result = run_tool(name, args)
        print(f"  执行 {name}({args}) => {result}")
    print()

    print("【小结】")
    print("  模型层：只输出 name + arguments，不执行代码。")
    print("  应用层：解析 tool_calls，调用 APP_FUNCTIONS 里的函数并返回结果。")
    print("=" * 60)


if __name__ == "__main__":
    main()
