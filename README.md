# LangChain 本地开发快速入门 (Ollama + uv)

这是一个基于 [LangChain](https://github.com/langchain-ai/langchain) 的极简示例项目，展示了如何利用 [uv](https://github.com/astral-sh/uv) 管理依赖，并调用本地 [Ollama](https://ollama.com/) 运行的大语言模型。

## 🛠 环境准备

1. **安装 uv**: 现代 Python 包管理工具。
```bash
curl -LsSf https://astral-sh/uv/install.sh | sh

```


2. **安装并运行 Ollama**: 确保本地已启动 Ollama 服务。
3. **下载模型**:
```bash
ollama pull llama3  # 或者你喜欢的其他模型，如 qwen2

```



## 🚀 快速开始

### 1. 初始化与安装依赖

使用 `uv` 自动创建虚拟环境并安装项目所需的全部依赖：

```bash
# 克隆或进入项目目录后执行
uv sync

# 如果是从零开始，请运行以下命令安装核心包
uv add langchain langchain-community langchain-ollama "httpx[socks]"

```

> **注意**: 安装 `httpx[socks]` 是为了解决在开启系统代理（SOCKS）环境下可能出现的连接报错。

### 2. 配置项目

项目核心代码位于 `main.py`。其逻辑如下：

* **模型**: 使用 `OllamaLLM` 连接本地服务。
* **模板**: 通过 `ChatPromptTemplate` 定义 AI 角色。
* **链 (Chain)**: 使用 LCEL (LangChain Expression Language) 语法 `prompt | model` 进行组合。

### 3. 运行程序

直接使用 `uv run` 执行脚本，无需手动激活环境：

```bash
uv run main.py

```

## 📝 核心代码示例 (`main.py`)

```python
from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate

# 初始化本地模型
model = OllamaLLM(model="llama3")

# 定义提示词模板
prompt = ChatPromptTemplate.from_template("你是一个资深的 AI 助手。请简要回答关于 {topic} 的问题。")

# 构建链
chain = prompt | model

if __name__ == "__main__":
    topic = "如何在 Mac mini 上部署本地大模型"
    # 流式输出结果
    for chunk in chain.stream({"topic": topic}):
        print(chunk, end="", flush=True)

```

## 💡 故障排除

* **ImportError (SOCKS proxy)**: 如果报错提示缺少 `socksio`，请确保运行了 `uv add "httpx[socks]"`。
* **连接拒绝 (Connection Refused)**: 请检查 Ollama 是否在后台运行（默认端口 11434）。
* **模型未找到**: 请确认 `OllamaLLM(model="...")` 中的名称与 `ollama list` 中的名称完全一致。


