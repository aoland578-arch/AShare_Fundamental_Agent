AShare_Fundamental_Agent/
│
├── .env                     # 环境变量（存放你的 OpenAI/DeepSeek API Key 等）
├── requirements.txt         # 依赖清单（langgraph, langchain, pydantic 等）
├── main.py                  # 🚀 系统的统一启动入口（直接运行这个文件）
│
├── core/                    # 🧠 核心流转引擎 (心脏)
│   ├── __init__.py
│   ├── state.py             # 极度重要！定义 AShareFundamentalState 数据字典
│   └── graph.py             # 图的拓扑逻辑：定义 Fan-out 和 Fan-in 的连线
│
├── config/                  # 📜 配置文件 (剧本)
│   ├── __init__.py
│   └── prompts.py           # 集中存放所有 Agent 的系统提示词 (PROMPT_CAUSE_ANALYST 等)
│
├── agents/                  # 🤖 智能体节点 (大脑)
│   ├── __init__.py
│   ├── news_node.py         # 节点1：新闻抓取
│   ├── cause_node.py        # 节点2：宏观原因分析逻辑
│   ├── logic_node.py        # 节点3：A股投资逻辑与板块映射
│   └── writer_node.py       # 节点4：Markdown 研报排版与生成
│
├── tools/                   # 🧰 工具箱 (手脚 - 方便未来扩展)
│   ├── __init__.py
│   └── fetchers.py          # fetch_news
│
├── ui/                      # 🌟 表现层 (Frontend) - 所有界面相关都在这里
│   ├── __init__.py
│   ├── app.py               # 👈 Streamlit 启动主入口
│   ├── components/          # 可复用的 UI 组件
│   └── assets/              # 静态资源 (Logo、自定义 CSS 样式等)
│
└── output/                  # 📁 产出物归档
    └── reports/             # 自动保存生成的 Markdown 投研报告