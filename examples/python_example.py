#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
BlueEagle AI Gateway - Python 调用示例
官方文档: https://ahg.codes
"""

from openai import OpenAI

# 初始化客户端 —— 仅需替换 base_url
client = OpenAI(
    api_key="YOUR_API_KEY",      # 替换为您的 API Key
    base_url="https://ahg.codes/v1"  # 蓝鹰网关统一入口
)

# 示例1: 基础对话 (Chat Completions)
def chat_completion_example():
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": "你是一个专业的AI助手。"},
            {"role": "user", "content": "请介绍一下蓝鹰AI网关的核心优势。"}
        ],
        temperature=0.7,
        max_tokens=2048
    )
    print("=== GPT-4o 回复 ===")
    print(response.choices[0].message.content)
    print(f"\n消耗 tokens: {response.usage.total_tokens}")

# 示例2: 流式输出 (Streaming)
def streaming_example():
    print("\n=== Claude 3.5 Sonnet 流式输出 ===")
    stream = client.chat.completions.create(
        model="claude-3-5-sonnet-20241022",
        messages=[
            {"role": "user", "content": "用三句话总结人工智能的发展趋势。"}
        ],
        stream=True
    )
    for chunk in stream:
        if chunk.choices[0].delta.content:
            print(chunk.choices[0].delta.content, end="", flush=True)
    print()

# 示例3: 多轮对话 (Multi-turn Conversation)
def multi_turn_example():
    messages = [
        {"role": "system", "content": "你是一个专业的编程助手。"},
        {"role": "user", "content": "Python中如何实现异步请求？"}
    ]

    # 第一轮
    response1 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    reply1 = response1.choices[0].message.content
    print("\n=== 第一轮回复 ===")
    print(reply1)

    # 将 assistant 回复加入上下文
    messages.append({"role": "assistant", "content": reply1})
    messages.append({"role": "user", "content": "请给出一个具体的代码示例。"})

    # 第二轮
    response2 = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    print("\n=== 第二轮回复 ===")
    print(response2.choices[0].message.content)

# 示例4: 图像生成 (DALL·E)
def image_generation_example():
    print("\n=== 图像生成示例 ===")
    response = client.images.generate(
        model="dall-e-3",
        prompt="一只蓝色的鹰在云端翱翔，科技感风格，高清",
        size="1024x1024",
        quality="standard",
        n=1
    )
    print(f"图像URL: {response.data[0].url}")

# 示例5: 嵌入向量 (Embeddings)
def embedding_example():
    print("\n=== 文本嵌入示例 ===")
    response = client.embeddings.create(
        model="text-embedding-3-small",
        input="蓝鹰AI网关提供极致性价比的大模型API服务"
    )
    print(f"向量维度: {len(response.data[0].embedding)}")
    print(f"前5个值: {response.data[0].embedding[:5]}")

if __name__ == "__main__":
    print("🦅 蓝鹰AI网关 - Python SDK 调用示例")
    print("=" * 50)

    chat_completion_example()
    streaming_example()
    multi_turn_example()
    # image_generation_example()  # 取消注释以测试图像生成
    # embedding_example()         # 取消注释以测试嵌入向量

    print("\n✅ 所有示例执行完毕！")
    print("📖 更多详情: https://ahg.codes")
