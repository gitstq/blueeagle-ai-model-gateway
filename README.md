<div align="center">

# 🦅 蓝鹰AI网关 | BlueEagle AI Gateway

**全球顶尖大模型统一API网关 · 一站式接入所有主流AI模型**

<p>
  <img src="https://img.shields.io/badge/充值比例-1:1-00C853?style=for-the-badge&logo=cashapp&logoColor=white" alt="1:1充值">
  <img src="https://img.shields.io/badge/消耗倍率-0.09x-FF6D00?style=for-the-badge&logo=fire&logoColor=white" alt="0.09x倍率">
  <img src="https://img.shields.io/badge/原生号池-100%25官方-2962FF?style=for-the-badge&logo=shield&logoColor=white" alt="原生官方号池">
  <img src="https://img.shields.io/badge/接口兼容-OpenAI规范-AA00FF?style=for-the-badge&logo=openai&logoColor=white" alt="OpenAI兼容">
</p>

<p>
  <a href="https://ahg.codes" target="_blank"><img src="https://img.shields.io/badge/🌐 官方网站-ahg.codes-00B0FF?style=flat-square" alt="官方网站"></a>
  <a href="https://ahg.codes" target="_blank"><img src="https://img.shields.io/badge/🚀 免费注册-立即体验-FFD600?style=flat-square" alt="免费注册"></a>
</p>

> <strong>🎯 开发者首选AI基础设施 —— 用1/10的成本，获得100%的原生官方体验</strong>

</div>

---

## 📖 简介 | Introduction

**蓝鹰AI网关（BlueEagle AI Gateway）** 是面向全球开发者与企业的顶尖大模型统一API接入平台。我们通过与OpenAI、Anthropic、Google等官方建立直连合作，为您提供一个极简、高速、稳定的AI模型调用入口。

无论您是个人开发者、创业团队，还是大型企业，蓝鹰网关都能让您以极致性价比，无缝接入全球最先进的AI能力。

**BlueEagle AI Gateway** is a unified API platform for global developers and enterprises to access top-tier AI models. Through direct partnerships with OpenAI, Anthropic, Google, and more, we provide a simple, fast, and stable gateway to the world's most advanced AI capabilities.

---

## ✨ 核心优势 | Core Advantages

| 特性 | 说明 | 优势 |
|------|------|------|
| 💰 **1:1 充值比例** | 充值1元人民币 = 1美元官方额度 | 无汇率损耗，透明公正 |
| ⚡ **0.09x 消耗倍率** | 仅为官方定价的 **9%** | 成本降低 **91%**，极致性价比 |
| 🛡️ **100%原生官方号池** | 直连官方API，无掺假、无共享、无二次中转 | 稳定、安全、可信赖 |
| 🎁 **免费测试额度** | 注册即送测试额度，零成本体验 | 先试后买，无风险 |
| ⚖️ **智能负载均衡** | 多账号自动调度，毫秒级故障切换 | 99.9%高可用保障 |
| 🔌 **零代码迁移** | 完全兼容OpenAI接口规范 | 一行代码替换 `base_url` 即可 |
| ♾️ **额度永久有效** | 按量计费，用多少付多少，不清零 | 灵活无压力 |

---

## 📋 支持模型 | Supported Models

| 厂商 | 模型系列 | 状态 |
|------|----------|------|
| **OpenAI** | GPT-4o, GPT-4o-mini, GPT-4-Turbo, GPT-4, GPT-3.5-Turbo, DALL·E, Whisper, TTS 等全系列 | ✅ 已上线 |
| **Anthropic** | Claude 3.5 Sonnet, Claude 3 Opus, Claude 3 Sonnet, Claude 3 Haiku 等全系列 | ✅ 已上线 |
| **Google** | Gemini 1.5 Pro, Gemini 1.5 Flash, Gemini 1.0 Pro 等全系列 | ✅ 已上线 |
| **Antigravity** | 全系列模型 | ✅ 已上线 |
| **DeepSeek** | DeepSeek-V3, DeepSeek-R1, DeepSeek-Coder 等 | 🚧 即将上线 |
| **阿里云** | 通义千问 Qwen 全系列 | 🚧 即将上线 |
| **Meta** | Llama 3 全系列 | 🚧 即将上线 |

> 💡 更多模型持续接入中，如有特定需求请联系客服。

---

## 🚀 快速开始 | Quick Start

只需将您的 `base_url` 替换为 `https://ahg.codes/v1`，即可无缝迁移。

### cURL 示例

```bash
curl https://ahg.codes/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_API_KEY" \
  -d '{
    "model": "gpt-4o",
    "messages": [{"role": "user", "content": "Hello, BlueEagle!"}]
  }'
```

### Python 示例

```python
from openai import OpenAI

client = OpenAI(
    api_key="YOUR_API_KEY",
    base_url="https://ahg.codes/v1"
)

response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "What is BlueEagle AI Gateway?"}
    ]
)

print(response.choices[0].message.content)
```

### Node.js 示例

```javascript
import OpenAI from 'openai';

const client = new OpenAI({
  apiKey: 'YOUR_API_KEY',
  baseURL: 'https://ahg.codes/v1',
});

async function main() {
  const completion = await client.chat.completions.create({
    model: 'gpt-4o',
    messages: [
      { role: 'system', content: 'You are a helpful assistant.' },
      { role: 'user', content: 'What is BlueEagle AI Gateway?' },
    ],
  });
  console.log(completion.choices[0].message.content);
}

main();
```

---

## 💰 充值与计费说明 | Pricing

### 计费公式

```
实际费用 = 官方定价 × 0.09 × 人民币美元汇率(按1:1计算)
```

### 价格示例对比

| 模型 | 官方定价 (USD/1M tokens) | 蓝鹰网关价格 (RMB/1M tokens) | 节省比例 |
|------|------------------------|---------------------------|---------|
| GPT-4o Input | $5.00 | ¥0.45 | **91%** |
| GPT-4o Output | $15.00 | ¥1.35 | **91%** |
| Claude 3.5 Sonnet Input | $3.00 | ¥0.27 | **91%** |
| Claude 3.5 Sonnet Output | $15.00 | ¥1.35 | **91%** |
| Gemini 1.5 Pro Input | $3.50 | ¥0.315 | **91%** |

### 充值方式

- 支持支付宝、微信等主流支付方式
- 1元人民币 = 1美元官方额度（1:1比例）
- 额度永久有效，不清零
- 按量计费，用多少扣多少

---

## ⚔️ 竞品对比 | Comparison

| 对比维度 | 蓝鹰AI网关 | 其他中转站A | 其他中转站B | 官方直连 |
|---------|-----------|-----------|-----------|---------|
| **充值比例** | 1:1 | 通常 1:0.8 ~ 1:0.9 | 通常 1:0.7 | 需外币卡 |
| **消耗倍率** | **0.09x** | 0.15x ~ 0.3x | 0.2x ~ 0.5x | 1.0x |
| **号池来源** | 100%原生官方 | 部分共享/二次中转 | 共享号池 | 官方直连 |
| **负载均衡** | ✅ 智能多账号 | ❌ 单账号 | ❌ 单账号 | - |
| **故障切换** | ✅ 毫秒级自动 | ❌ 手动处理 | ❌ 手动处理 | - |
| **免费测试** | ✅ 注册即送 | ❌ 或额度极少 | ❌ 或额度极少 | ❌ |
| **接口兼容** | 100% OpenAI规范 | 部分兼容 | 部分兼容 | 官方规范 |
| **额度有效期** | ♾️ 永久有效 | 通常有期限 | 通常有期限 | 官方政策 |

---

## 📞 联系与支持 | Support

- 🌐 **官方网站**: [https://ahg.codes](https://ahg.codes)
- 📧 **邮箱支持**: support@ahg.codes
- 💬 **在线咨询**: 请访问官网右下角在线客服

---

## ⚠️ 免责声明 | Disclaimer

1. 蓝鹰AI网关仅作为官方API的聚合转发层，所有模型能力、内容政策及使用条款均遵循各官方厂商规定。
2. 用户在使用本服务时，应遵守中华人民共和国相关法律法规及国际适用法规。
3. 本服务不对生成内容的准确性、完整性或适用性做任何担保，用户需自行判断使用。
4. 价格与费率可能根据市场情况调整，请以官网最新公示为准。

---

<div align="center">

**Made with 💙 for developers worldwide**

<a href="https://ahg.codes" target="_blank"><strong>🦅 立即访问 ahg.codes，开启您的AI之旅 →</strong></a>

</div>
