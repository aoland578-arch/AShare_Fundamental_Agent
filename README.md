# AShare Fundamental Agent

A 股新闻基本面深度推演与投研报告生成系统，基于 LangGraph + LangChain，支持并发推演与研报生成，也支持 Streamlit 对话式交互。

## 目录结构

```
AShare_Fundamental_Agent/
├── agents/       # 节点逻辑
├── config/       # 提示词与模型配置
├── core/         # 状态与图拓扑
├── tools/        # 新闻抓取与工具函数
├── output/       # 研报输出
├── main.py       # 主流程入口
└── requirements.txt

ui/
└── app.py        # Streamlit 对话入口
```

## 环境准备

1. 安装依赖

```
pip install -r AShare_Fundamental_Agent/requirements.txt
```

2. 配置密钥

在 `AShare_Fundamental_Agent/.env` 中设置其一：

```
DASHSCOPE_API_KEY=你的key
```

或

```
OPENAI_API_KEY=你的key
```

## 运行主流程

```
python AShare_Fundamental_Agent/main.py
```

生成研报路径：

```
AShare_Fundamental_Agent/output/reports/latest_report.md
```

## 运行 UI

```
streamlit run ui/app.py
```

## 说明

- `news_fetcher_node` 可改为接入真实新闻源或使用 Mock 数据
- `config/llm.py` 统一封装模型创建，支持 qwen 与 OpenAI
