# SectorIQ
SectorIQ is an AI-driven platform for extracting meaningful insights on various industries, and analyzing various markets and companies quantitatively.
Quintessentially, it is a sector intelligence platform, which comprises a research workspace, for delving into any relevant industry and its current affairs. The report generated consists of various segments, including Executive Summary, Industry Overview, Market Trends and Developments, Growth Drivers, Future Outlook, Key Findings, and Sources. The generated report can also be downloaded in the form of a PDF.

## Why SectorIQ
Industry and sector research is an important task for professional services, financial analysis, and strategic decision-making. Analysts often have to manually collect information like financial statements, company reports, statistics etc. scattered across multiple sources. This is then integrated, preprocessed and passed through the conduit of transformation, analysis and result consolidation. Manual extraction of relevant information after perusing lengthy documents, can be both time-consuming, error-prone and inefficent.
Hence, SectorIQ, automates the entire process, through this workflow:
1. The user submits a query in natural language, and the AI agent identifies the relevant sector/industry and compiles a report in the requested format, based on web search and LLM knowledge base. It additionally employs RAG (Retrieval Augmented Generation) workflow to extract relevant information and uses it to consolidate the final report.
2. The user can additionally switch to Quantitative Analysis tab for uploading CSV or Excel data sheets, which are then analysed by the AI agent and external data profiling tools (FG-Data-Profiling) to generate interactive charts, dataset summary, and quantitative metrics like Market Share, CAGR(Compounded Annual Growth Rate) and Growth Rate.

## Tech Stack and Workflow
The application features a single research agent, implemented via LangGraph and LangChain, and supports multiple tools for extended capabilities. The tools include:
1. Web Search-integrated with external webs search tool, through Tavily, to ensure that the agent's responses and research findings are grounded, and verifiable. Anything that is not present in the agent's knowledge base is looked up the web.
2. Analyze Datasets: tool for data profiling, visual and quantitative representation of the uploaded datasets.
3. Search Documents: this constitutes the RAG (Retrieval Augmented Generation) workflow, which enables the agent to extract meaningful information from relevant uploaded documents and return grounded, reliable results from company reports and other data.

Gemini-2.5-flash model is the Large Language Model, that acts as the brain of the agent, helping it reason, act and adapt.
The workflow is as follows:
1. Query understanding
   
   Identify the sector, research objectives, geography, time period and companies of interest.
2. Research planning
   
   Decide which information needs to be collected and which tools to invoke.
3. Web research
   
   Search for industry trends, market developments, news, reports and company information.
4. Document intelligence (RAG)
   
   Retrieve relevant passages from annual reports, financial statements and other research documents.
5. Quantitative analysis
   
   Use Python to compare revenue, profitability, growth and other available financial indicators.
6. Insight generation
   
   Synthesise the collected evidence into opportunities, threats, competitive dynamics and industry trends.
7. Report generation
   
   Generate a structured report with citations, tables, charts and a research trace.
