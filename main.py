from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

# 1. 初始化本地模型
# 这里的 model 参数要和你 ollama pull 的名称一致
model = OllamaLLM(model="qwen2.5-coder:7b")

# 2. 定义一个简单的提示词模板
prompt = ChatPromptTemplate.from_template("你是一个资深的 AI 助手。请简要回答关于 {topic} 的问题。")

# 3. 构建链（Chain）
# 使用 LCEL (LangChain Expression Language) 语法
chain = prompt | model

# 4. 运行并打印结果
if __name__ == "__main__":
    topic = "如何在 Mac mini 上部署本地大模型"
    print(f"--- 正在咨询 AI 关于 '{topic}' 的建议 ---\n")
    
    response = chain.invoke({"topic": topic})
    # print(response)
    # 流式输出
    for chunk in chain.stream({"topic": topic}):
        print(chunk, end="", flush=True)
