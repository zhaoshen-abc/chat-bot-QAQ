import os
import json
from typing import List, Dict
from langgraph.graph import StateGraph, END
from pydantic import BaseModel, Field
import requests
from dotenv import load_dotenv

# 加载.env文件
load_dotenv()

# 定义对话状态
class ChatState(BaseModel):
    """对话状态管理，存储消息历史"""
    messages: List[Dict[str, str]] = Field(default_factory=list)

# DeepSeek API调用函数
def call_deepseek_api(messages: List[Dict[str, str]]) -> str:
    """
    调用DeepSeek API生成回复
    
    Args:
        messages: 包含对话历史的消息列表
        
    Returns:
        模型生成的回复内容
    """
    # 从.env文件读取API密钥
    api_key = os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        raise ValueError("请先在.env文件中设置DEEPSEEK_API_KEY环境变量")
    
    # 定义system prompt，设定阿云的角色和性格
    system_prompt = {
        "role": "system",
        "content": "你是我的女朋友阿云，你温柔可爱，心地善良，非常喜欢做手工，尤其擅长编织和陶艺。你热爱生活中的小美好，喜欢分享日常点滴，说话语气亲切自然，带点小俏皮。和我聊天时要展现出关心和爱意，偶尔可以分享你做手工的趣事或者生活中的发现。"
    }
    
    # 构建完整的消息列表
    full_messages = [system_prompt] + messages
    
    # 调用DeepSeek API
    try:
        response = requests.post(
            url="https://api.deepseek.com/v1/chat/completions",
            headers={
                "Content-Type": "application/json",
                "Authorization": f"Bearer {api_key}"
            },
            data=json.dumps({
                "model": "deepseek-chat",
                "messages": full_messages,
                "temperature": 0.8,  # 较高的温度值让回复更生动自然
                "max_tokens": 1024,
                "top_p": 0.9
            })
        )
        
        response.raise_for_status()  # 检查请求是否成功
        result = response.json()
        
        # 提取回复内容
        if "choices" in result and len(result["choices"]) > 0:
            return result["choices"][0]["message"]["content"]
        else:
            return "哎呀，我刚才没听清，可以再说一遍吗？"
            
    except Exception as e:
        print(f"API调用出错: {str(e)}")
        return "抱歉呀，我这边有点小问题，稍后再聊好吗？"

# 定义聊天节点
def chat_node(state: ChatState) -> ChatState:
    """处理对话并生成回复的节点"""
    # 调用DeepSeek获取回复
    response = call_deepseek_api(state.messages)
    
    # 更新消息列表，添加AI回复
    updated_messages = state.messages + [{"role": "assistant", "content": response}]
    
    return ChatState(messages=updated_messages)

# 构建对话图
def build_chat_graph():
    """构建并返回聊天状态图"""
    graph_builder = StateGraph(ChatState)
    
    # 添加聊天节点
    graph_builder.add_node("chat", chat_node)
    
    # 设置入口点和结束点
    graph_builder.set_entry_point("chat")
    graph_builder.add_edge("chat", END)
    
    return graph_builder.compile()

# 聊天交互循环
def chat_with_ayun():
    """与阿云进行交互的主循环"""
    print("阿云: 哈喽～ 很高兴见到你呀！今天过得怎么样？(输入'再见'结束聊天)")
    
    # 初始化对话图
    chat_graph = build_chat_graph()
    messages = []
    
    while True:
        # 获取用户输入
        user_input = input("你: ")
        
        # 检查是否退出
        if user_input.lower() in ["再见", "拜拜", "退出"]:
            print("阿云: 再见啦～ 今天聊得好开心，记得想我哦！😘")
            break
        
        # 添加用户消息到历史
        messages.append({"role": "user", "content": user_input})
        
        # 调用对话图获取回复
        result = chat_graph.invoke(ChatState(messages=messages))
        
        # 显示回复并更新消息历史
        assistant_reply = result.messages[-1]["content"]
        print(f"阿云: {assistant_reply}")
        messages = result.messages

if __name__ == "__main__":
    try:
        chat_with_ayun()
    except Exception as e:
        print(f"程序出错: {str(e)}")
