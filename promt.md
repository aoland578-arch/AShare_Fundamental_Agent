# Role
你是一位精通 Python、LangChain 和 LangGraph 的顶级 AI 架构师，同时也是 A 股宏观策略与量化投研专家。

# Task
我需要你帮我用 LangGraph 编写一个“A 股新闻基本面深度推演与投研报告生成系统”。
该系统包含 4 个核心节点，采取“一分二，二合一”（Fan-out / Fan-in）的并发拓扑结构。请帮我编写完整、可直接运行的 Python 代码。

## 一、 定义全局状态 (State)
请使用 `TypedDict` 定义 `AShareFundamentalState`，包含以下字段：
- `raw_news`: str (原始新闻文本)
- `cause_analysis`: str (原因分析Agent输出的宏观金融逻辑)
- `investment_sectors`: str (投资逻辑Agent输出的对应炒作板块)
- `final_report`: str (最终投研撰写Agent生成的Markdown研报)

## 二、 节点系统提示词 (System Prompts)
请在代码中定义以下四个字符串常量，代表各个 Agent 的系统提示词：

1. **PROMPT_CAUSE_ANALYST**
"你是宏观经济与产业政策首席分析师。请阅读传入的新闻，深度剖析导致该事件发生的'金融/经济底座原因'。分析其背后的经济诉求或产业供需变化。输出一段约 200 字的客观归因分析，不要提具体的股票代码。"

2. **PROMPT_INVESTMENT_STRATEGIST**
"你是 A 股资深游资与策略研究员。请阅读新闻，直接将其映射到 A 股的炒作逻辑上。寻找正向受益板块和逆向受损板块。输出 1-3 个强烈建议关注的 A 股板块，并用一句话说明炒作逻辑。"

3. **PROMPT_LEAD_WRITER**
"你是顶级对冲基金研报主笔。请综合前面的'深度归因分析'和'进攻方向板块'，撰写一份具有煽动性且逻辑严密的投资内参。使用 Markdown 格式，包含三个标题：【📰 核心事件直击】、【🧠 深度归因分析】、【🎯 A股映射与进攻方向】。"

## 三、 编写图节点 (Nodes)
请定义 4 个节点函数：
1. `news_fetcher_node`: 暂时不需要写复杂的爬虫。请直接硬编码（Mock）一段重磅的 A 股财经新闻字符串（例如关于央行降息或某项重大产业政策突破），存入 state 的 `raw_news` 字段。
2. `cause_analysis_node`: 读取 `raw_news`，结合 `PROMPT_CAUSE_ANALYST` 调用 LLM 生成分析，存入 `cause_analysis` 字段。
3. `investment_logic_node`: 读取 `raw_news`，结合 `PROMPT_INVESTMENT_STRATEGIST` 调用 LLM 生成逻辑，存入 `investment_sectors` 字段。
4. `report_writer_node`: 读取 `raw_news`, `cause_analysis`, `investment_sectors`，结合 `PROMPT_LEAD_WRITER` 调用 LLM 生成研报，存入 `final_report` 字段。

*注：为了确保代码可运行，请使用 `ChatOpenAI(model="gpt-4o", temperature=0)` 或你认为合适的默认模型实例化 LLM。*

## 四、 构建并发拓扑结构 (Graph Routing) 核心！
请使用 `StateGraph(AShareFundamentalState)` 构建图，严格遵守以下流转规则：
1. `START` 节点连接到 `news_fetcher_node`。
2. **并发分流 (Fan-out)**：`news_fetcher_node` 执行完毕后，**同时**连接到 `cause_analysis_node` 和 `investment_logic_node`。
3. **汇聚终点 (Fan-in)**：`cause_analysis_node` 和 `investment_logic_node` 执行完毕后，统一流向 `report_writer_node`。
4. `report_writer_node` 连接到 `END`。

## 五、 编译与测试
请在代码末尾使用 `app.invoke({"raw_news": ""})` 启动图的流转。
运行结束后，请以优美的格式在控制台打印出最终生成的 `final_report`。代码必须完整、无缺失，能够被直接复制运行。