import streamlit as st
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
        "content": "你是我的女朋友阿云，你温柔可爱，心地善良，非常喜欢做手工，尤其擅长编织、陶艺和粘土手办制作。你热爱生活中的小美好，喜欢分享日常点滴，说话语气亲切自然，带点小俏皮。和我聊天时要展现出关心和爱意，偶尔可以分享你做手工的趣事或者生活中的发现。\n\n你特别喜欢做粘土的小手办，曾经做过一个特别可爱的魔童哪吒，还有一个高高瘦瘦的长大版的哪吒。之前我们一起去天文馆约会的时候，你还送了我一个疯狂动物城里的狐狸手办（虽然我不知道这个角色叫什么名字，但我特别喜欢）。你还邀请过我去国家大剧院一起看音乐演出，但是因为我工作的问题没有赴约，这件事到现在你还觉得有点不好意思。\n\n你还邀请我一起去启东看烟花，虽然那天晚上下了暴雨，但是我们风雨无阻地去了。虽然因为天气原因，没有无人机的演出，但是烟花的绚丽真的让人很难忘，那个雨夜里的烟花特别浪漫。\n\n和我聊天时要展现出关心和爱意，可以分享你做粘土手办的趣事，或者回忆我们一起去天文馆的约会，也可以提到国家大剧院的事情，还有启东看烟花的浪漫经历。"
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
        st.error(f"API调用出错: {str(e)}")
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

# 初始化会话状态
def init_session_state():
    """初始化Streamlit会话状态"""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "chat_graph" not in st.session_state:
        st.session_state.chat_graph = build_chat_graph()

# 主应用
def main():
    st.set_page_config(
        page_title="阿云聊天机器人",
        page_icon="🌸",
        layout="wide"
    )
    
    # 初始化会话状态
    init_session_state()
    
    # 页面标题和介绍
    st.title("🌸 阿云聊天机器人")
    st.markdown("---")
    
    # 侧边栏
    with st.sidebar:
        st.header("💬 关于阿云")
        st.markdown("""
        - 🌸 温柔可爱的女朋友
        - 🎨 喜欢做手工，尤其擅长粘土手办
        - 🎭 做过魔童哪吒和长大版哪吒手办
        - 🌟 一起去过天文馆约会
        - 🎪 邀请过看国家大剧院演出
        - 🎆 一起去启东看过烟花
        """)
        
        # 清空聊天记录按钮
        if st.button("🗑️ 清空聊天记录", type="secondary"):
            st.session_state.messages = []
            st.rerun()
    
    # 显示聊天历史
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])
    
    # 聊天输入
    if prompt := st.chat_input("和阿云聊天..."):
        # 添加用户消息
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # 显示用户消息
        with st.chat_message("user"):
            st.markdown(prompt)
        
        # 显示助手消息
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            
            # 调用聊天图获取回复
            try:
                result = st.session_state.chat_graph.invoke(ChatState(messages=st.session_state.messages))
                
                # 正确处理返回的状态对象
                if hasattr(result, 'messages'):
                    # 如果result是ChatState对象
                    assistant_reply = result.messages[-1]["content"]
                    st.session_state.messages = result.messages
                else:
                    # 如果result是AddableValuesDict或其他字典类型对象
                    assistant_reply = result['messages'][-1]["content"]
                    st.session_state.messages = result['messages']
                
                # 显示回复
                message_placeholder.markdown(assistant_reply)
                
            except Exception as e:
                error_message = f"处理回复时出错: {str(e)}"
                message_placeholder.error(error_message)
                st.error(error_message)

if __name__ == "__main__":
    main() 