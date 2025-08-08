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

## 运行方式

### 方式一：Streamlit Web应用（推荐）

运行Streamlit应用，提供现代化的Web界面：

```bash
streamlit run app.py
```

然后在浏览器中打开显示的地址（通常是 http://localhost:8501）

### 方式二：命令行版本

运行传统的命令行版本：

```bash
python chatbot.py
```

## 功能特点

- 🌸 模拟女朋友阿云的角色，温柔可爱，喜欢做手工
- 💬 支持自然对话交互
- 🎨 使用 DeepSeek API 进行智能回复
- 📝 支持对话历史记录
- 🎭 包含丰富的角色背景故事：
  - 喜欢做粘土手办，做过魔童哪吒和长大版哪吒
  - 一起去过天文馆约会，送过疯狂动物城狐狸手办
  - 邀请过看国家大剧院演出
  - 一起去启东看过烟花

## Streamlit应用特色

- 🎨 现代化的Web界面
- 💬 实时聊天体验
- 📊 侧边栏显示阿云信息
- 🗑️ 一键清空聊天记录
- 📱 响应式设计，支持移动端

## 退出聊天

- **Streamlit版本**：直接关闭浏览器标签页
- **命令行版本**：输入 "再见"、"拜拜" 或 "退出" 可以结束聊天。 