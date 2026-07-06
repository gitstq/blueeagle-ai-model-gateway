#!/bin/bash
# BlueEagle AI Gateway - cURL 调用示例
# 官方文档: https://ahg.codes

API_KEY="YOUR_API_KEY"
BASE_URL="https://ahg.codes/v1"

echo "🦅 蓝鹰AI网关 - cURL 调用示例"
echo "=============================="

# 示例1: 基础对话 (Chat Completions)
echo -e "\n=== 示例1: GPT-4o 基础对话 ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [
      {"role": "system", "content": "你是一个专业的AI助手。"},
      {"role": "user", "content": "请介绍一下蓝鹰AI网关的核心优势。"}
    ],
    "temperature": 0.7,
    "max_tokens": 2048
  }' | jq -r '.choices[0].message.content'

# 示例2: 流式输出 (Streaming)
echo -e "\n\n=== 示例2: Claude 3.5 Sonnet 流式输出 ==="
curl -s "$BASE_URL/chat/completions" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "claude-3-5-sonnet-20241022",
    "messages": [
      {"role": "user", "content": "用三句话总结人工智能的发展趋势。"}
    ],
    "stream": true
  }' | while IFS= read -r line; do
    if [[ "$line" == data:* ]]; then
      content=$(echo "$line" | sed 's/^data: //' | jq -r '.choices[0]?.delta?.content // empty' 2>/dev/null)
      if [ -n "$content" ]; then
        printf "%s" "$content"
      fi
    fi
  done
echo

# 示例3: 获取模型列表
echo -e "\n\n=== 示例3: 获取可用模型列表 ==="
curl -s "$BASE_URL/models" \
  -H "Authorization: Bearer $API_KEY" | jq -r '.data[] | "\(.id)"' | head -10

# 示例4: 嵌入向量 (Embeddings)
echo -e "\n\n=== 示例4: 文本嵌入 ==="
curl -s "$BASE_URL/embeddings" \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer $API_KEY" \
  -d '{
    "model": "text-embedding-3-small",
    "input": "蓝鹰AI网关提供极致性价比的大模型API服务"
  }' | jq '.data[0].embedding | length'

echo -e "\n\n✅ 所有示例执行完毕！"
echo "📖 更多详情: https://ahg.codes"
