"""
完整的模型层 Function Calling 展示

展示从「请求结构」到「响应结构」的完整模型层数据流，
并可选使用真实 OpenAI API 或本地模拟。
"""

import json
import os
from typing import Any, Callable, Dict, List, Optional

# =============================================================================
# 一、工具定义（Tools Schema）- 发给模型层的「工具清单」
# =============================================================================

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "查询指定城市的当前天气，包括温度和天气状况",
            "parameters": {
                "type": "object",
                "properties": {
                    "city": {"type": "string", "description": "城市名称，如北京、上海"},
                    "unit": {
                        "type": "string",
                        "enum": ["celsius", "fahrenheit"],
                        "description": "温度单位，默认 celsius",
                    },
                },
                "required": ["city"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "compute",
            "description": "执行数学表达式计算，支持 + - * / 和括号",
            "parameters": {
                "type": "object",
                "properties": {
                    "expression": {"type": "string", "description": "数学表达式，例如 1+2*3 或 (10-2)/4"},
                },
                "required": ["expression"],
            },
        },
    },
    {
        "type": "function",
        "function": {
            "name": "search_product",
            "description": "根据关键词搜索商品名称和价格",
            "parameters": {
                "type": "object",
                "properties": {
                    "keyword": {"type": "string", "description": "搜索关键词"},
                    "max_results": {"type": "integer", "description": "最多返回几条，默认 5", "default": 5},
                },
                "required": ["keyword"],
            },
        },
    },
]

# =============================================================================
# 二、应用层：真实可执行的函数（模型不会执行，只产出「调用谁+参数」）
# =============================================================================

def get_weather(city: str, unit: str = "celsius") -> str:
    return json.dumps({"city": city, "temperature": 15, "unit": unit, "condition": "晴"}, ensure_ascii=False)

def compute(expression: str) -> str:
    try:
        # 仅演示用，生产环境需用安全计算方式
        result = eval(expression)
        return str(result)
    except Exception as e:
        return json.dumps({"error": str(e)}, ensure_ascii=False)

def search_product(keyword: str, max_results: int = 5) -> str:
    # 模拟商品库
    products = [
        {"name": "无线耳机", "price": 199},
        {"name": "机械键盘", "price": 399},
        {"name": "蓝牙音箱", "price": 299},
        {"name": "无线鼠标", "price": 89},
    ]
    matched = [p for p in products if keyword in p["name"]][:max_results]
    if not matched:
        matched = [{"name": f"示例商品-{keyword}", "price": 99}]
    return json.dumps(matched, ensure_ascii=False)

APP_FUNCTIONS: Dict[str, Callable[..., Any]] = {
    "get_weather": get_weather,
    "compute": compute,
    "search_product": search_product,
}

# =============================================================================
# 三、完整的「发给模型层的请求」结构（与 OpenAI API 一致）
# =============================================================================

def build_chat_request(user_message: str) -> Dict[str, Any]:
    """构建完整的聊天请求体（模型层输入）"""
    return {
        "model": "gpt-4o-mini",  # 或 gpt-4o / 其他支持 function calling 的模型
        "messages": [
            {
                "role": "system",
                "content": "你是一个助手，可以根据用户需求调用工具。请根据用户意图选择合适的一个或多个工具并填写正确参数。",
            },
            {
                "role": "user",
                "content": user_message,
            },
        ],
        "tools": TOOLS,
        "tool_choice": "auto",  # "auto" | "none" | {"type": "function", "function": {"name": "get_weather"}}
        "temperature": 0.2,
    }

# =============================================================================
# 四、完整的「模型层返回的响应」结构（与 OpenAI API 一致）
# =============================================================================

def build_mock_response(user_message: str) -> Dict[str, Any]:
    """
    模拟模型层完整响应结构。
    真实调用时，这就是 openai.chat.completions.create() 的返回格式。
    """
    user = user_message.strip()
    tool_calls_payload = []

    if "天气" in user or "weather" in user.lower():
        tool_calls_payload.append({
            "id": "call_weather_001",
            "type": "function",
            "function": {
                "name": "get_weather",
                "arguments": json.dumps({"city": "北京", "unit": "celsius"}, ensure_ascii=False),
            },
        })
    if "算" in user or "计算" in user or "+" in user or "compute" in user.lower():
        tool_calls_payload.append({
            "id": "call_compute_001",
            "type": "function",
            "function": {
                "name": "compute",
                "arguments": json.dumps({"expression": "1+2*3"}, ensure_ascii=False),
            },
        })
    if "商品" in user or "搜索" in user or "search" in user.lower():
        tool_calls_payload.append({
            "id": "call_search_001",
            "type": "function",
            "function": {
                "name": "search_product",
                "arguments": json.dumps({"keyword": "无线", "max_results": 3}, ensure_ascii=False),
            },
        })

    if not tool_calls_payload:
        # 模型决定不调用工具，只返回文本
        return {
            "id": "chatcmpl-mock",
            "object": "chat.completion",
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": "assistant",
                        "content": "我没有找到需要调用的工具，请说明您的需求。",
                    },
                    "finish_reason": "stop",
                }
            ],
            "usage": {"prompt_tokens": 100, "completion_tokens": 20, "total_tokens": 120},
        }

    # 模型决定调用工具：返回 message 带 tool_calls，content 可能为空
    return {
        "id": "chatcmpl-mock",
        "object": "chat.completion",
        "choices": [
            {
                "index": 0,
                "message": {
                    "role": "assistant",
                    "content": None,  # 当有 tool_calls 时，content 常为 null
                    "tool_calls": tool_calls_payload,
                },
                "finish_reason": "tool_calls",
            }
        ],
        "usage": {"prompt_tokens": 150, "completion_tokens": 80, "total_tokens": 230},
    }

# =============================================================================
# 五、可选：真实调用 OpenAI 模型层（需设置环境变量 OPENAI_API_KEY）
# =============================================================================

def call_openai_if_available(user_message: str) -> Optional[Dict[str, Any]]:
    """若配置了 OPENAI_API_KEY，则真实请求模型层并返回完整响应"""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        return None
    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        req = build_chat_request(user_message)
        resp = client.chat.completions.create(
            model=req["model"],
            messages=req["messages"],
            tools=req["tools"],
            tool_choice=req["tool_choice"],
            temperature=req["temperature"],
        )
        choice = resp.choices[0]
        msg = choice.message
        tool_calls = getattr(msg, "tool_calls", None) or []
        return {
            "id": resp.id,
            "object": getattr(resp, "object", "chat.completion"),
            "choices": [
                {
                    "index": 0,
                    "message": {
                        "role": msg.role,
                        "content": getattr(msg, "content", None),
                        "tool_calls": [
                            {
                                "id": t.id,
                                "type": getattr(t, "type", "function"),
                                "function": {"name": t.function.name, "arguments": t.function.arguments},
                            }
                            for t in tool_calls
                        ] if tool_calls else None,
                    },
                    "finish_reason": choice.finish_reason,
                }
            ],
            "usage": {
                "prompt_tokens": resp.usage.prompt_tokens,
                "completion_tokens": resp.usage.completion_tokens,
                "total_tokens": resp.usage.total_tokens,
            },
        }
    except ImportError:
        return None
    except Exception as e:
        print(f"[警告] 真实 API 调用失败: {e}")
        return None

# =============================================================================
# 六、从「模型层响应」解析 tool_calls 并在应用层执行
# =============================================================================

def parse_and_execute_tool_calls(response: Dict[str, Any]) -> List[Dict[str, Any]]:
    """从完整模型响应中解析 tool_calls，执行应用层函数，返回结果列表"""
    message = response["choices"][0]["message"]
    tool_calls = message.get("tool_calls") or []
    results = []
    for tc in tool_calls:
        name = tc["function"]["name"]
        try:
            args = json.loads(tc["function"]["arguments"])
        except json.JSONDecodeError:
            args = {}
        result = run_tool(name, args)
        results.append({"id": tc["id"], "name": name, "arguments": args, "result": result})
    return results

def run_tool(name: str, arguments: Dict[str, Any]) -> Any:
    if name not in APP_FUNCTIONS:
        return json.dumps({"error": f"未知工具: {name}"}, ensure_ascii=False)
    fn = APP_FUNCTIONS[name]
    return fn(**arguments)

# =============================================================================
# 七、主流程：完整展示「请求 → 模型层响应 → 解析 → 应用层执行」
# =============================================================================

def main():
    user_message = "北京天气怎么样？再算一下 1+2*3，然后搜索一下无线商品。"

    print("=" * 70)
    print("完整的模型层 Function Calling 展示")
    print("=" * 70)

    # ---------- 1. 完整请求（发给模型层）----------
    request = build_chat_request(user_message)
    print("\n【1】发给模型层的完整请求 (request body)")
    print("-" * 70)
    print(json.dumps(request, ensure_ascii=False, indent=2))
    print("-" * 70)

    # ---------- 2. 调用模型层（真实 API 或模拟）----------
    response = call_openai_if_available(user_message)
    if response is None:
        response = build_mock_response(user_message)
        print("\n【2】模型层完整响应 (mock，未使用 API)")
    else:
        print("\n【2】模型层完整响应 (真实 OpenAI API)")
    print("-" * 70)
    print(json.dumps(response, ensure_ascii=False, indent=2))
    print("-" * 70)

    # ---------- 3. 解析 model message：content vs tool_calls ----------
    msg = response["choices"][0]["message"]
    print("\n【3】助手消息结构 (choices[0].message)")
    print("  role:", msg.get("role"))
    print("  content:", repr(msg.get("content")))
    print("  tool_calls 数量:", len(msg.get("tool_calls") or []))
    for i, tc in enumerate(msg.get("tool_calls") or [], 1):
        print(f"    [{i}] id={tc['id']}, type={tc['type']}, function.name={tc['function']['name']}")
        print(f"        function.arguments={tc['function']['arguments']}")

    # ---------- 4. 应用层执行 tool_calls ----------
    executed = parse_and_execute_tool_calls(response)
    print("\n【4】应用层根据 tool_calls 执行结果")
    for x in executed:
        print(f"  {x['name']}({x['arguments']}) => {x['result']}")

    # ---------- 5. 若使用真实 API，可把 tool 结果再送回模型生成最终回复 ----------
    print("\n【5】完整链路小结")
    print("  请求: messages + tools → 模型层")
    print("  模型层输出: message.tool_calls (name + arguments)")
    print("  应用层: 根据 tool_calls 执行本地函数，得到 result")
    print("  (可选) 将 result 作为 tool 消息追加到 messages，再次请求模型得到最终自然语言回复")
    print("=" * 70)


if __name__ == "__main__":
    main()
