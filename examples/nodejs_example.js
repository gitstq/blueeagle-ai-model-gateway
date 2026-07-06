/**
 * BlueEagle AI Gateway - Node.js 调用示例
 * 官方文档: https://ahg.codes
 */

import OpenAI from 'openai';

// 初始化客户端 —— 仅需替换 baseURL
const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',         // 替换为您的 API Key
  baseURL: 'https://ahg.codes/v1', // 蓝鹰网关统一入口
});

// 示例1: 基础对话 (Chat Completions)
async function chatCompletionExample() {
  const completion = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: '你是一个专业的AI助手。' },
      { role: 'user', content: '请介绍一下蓝鹰AI网关的核心优势。' },
    ],
    temperature: 0.7,
    max_tokens: 2048,
  });

  console.log('=== GPT-4o 回复 ===');
  console.log(completion.choices[0].message.content);
  console.log(`\n消耗 tokens: ${completion.usage.total_tokens}`);
}

// 示例2: 流式输出 (Streaming)
async function streamingExample() {
  console.log('\n=== Claude 3.5 Sonnet 流式输出 ===');
  const stream = await client.chat.completions.create({
    model: 'claude-3-5-sonnet-20241022',
    messages: [
      { role: 'user', content: '用三句话总结人工智能的发展趋势。' },
    ],
    stream: true,
  });

  for await (const chunk of stream) {
    if (chunk.choices[0]?.delta?.content) {
      process.stdout.write(chunk.choices[0].delta.content);
    }
  }
  console.log();
}

// 示例3: 多轮对话 (Multi-turn Conversation)
async function multiTurnExample() {
  const messages = [
    { role: 'system', content: '你是一个专业的编程助手。' },
    { role: 'user', content: 'JavaScript中如何实现异步请求？' },
  ];

  // 第一轮
  const response1 = await client.chat.completions.create({
    model: 'gpt-4o-mini',
    messages,
  });
  const reply1 = response1.choices[0].message.content;
  console.log('\n=== 第一轮回复 ===');
  console.log(reply1);

  // 将 assistant 回复加入上下文
  messages.push({ role: 'assistant', content: reply1 });
  messages.push({ role: 'user', content: '请给出一个具体的代码示例。' });

  // 第二轮
  const response2 = await client.chat.completions.create({
    model: 'gpt-4o-mini',
    messages,
  });
  console.log('\n=== 第二轮回复 ===');
  console.log(response2.choices[0].message.content);
}

// 示例4: 嵌入向量 (Embeddings)
async function embeddingExample() {
  console.log('\n=== 文本嵌入示例 ===');
  const response = await client.embeddings.create({
    model: 'text-embedding-3-small',
    input: '蓝鹰AI网关提供极致性价比的大模型API服务',
  });
  console.log(`向量维度: ${response.data[0].embedding.length}`);
  console.log(`前5个值: ${response.data[0].embedding.slice(0, 5)}`);
}

// 主函数
async function main() {
  console.log('🦅 蓝鹰AI网关 - Node.js SDK 调用示例');
  console.log('='.repeat(50));

  try {
    await chatCompletionExample();
    await streamingExample();
    await multiTurnExample();
    // await embeddingExample(); // 取消注释以测试嵌入向量

    console.log('\n✅ 所有示例执行完毕！');
    console.log('📖 更多详情: https://ahg.codes');
  } catch (error) {
    console.error('❌ 执行出错:', error.message);
    process.exit(1);
  }
}

main();
