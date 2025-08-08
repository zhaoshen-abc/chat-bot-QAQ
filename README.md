# 阿云聊天机器人

这是一个基于 DeepSeek API 的聊天机器人，模拟女朋友阿云的角色。

## 安装依赖

```bash
pip install -r requirements.txt
```

## 配置环境变量

1. 在项目根目录创建 `.env` 文件
2. 在 `.env` 文件中添加你的 DeepSeek API 密钥：

```env
DEEPSEEK_API_KEY=your_deepseek_api_key_here
```

请将 `your_deepseek_api_key_here` 替换为你的实际 DeepSeek API 密钥。

## 运行聊天机器人

```bash
python chatbot.py
```

## 功能特点

- 模拟女朋友阿云的角色，温柔可爱，喜欢做手工
- 支持自然对话交互
- 使用 DeepSeek API 进行智能回复
- 支持对话历史记录

## 退出聊天

输入 "再见"、"拜拜" 或 "退出" 可以结束聊天。 