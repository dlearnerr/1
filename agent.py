!pip install -q agno yfinance

import os
from agno.agent import Agent
from agno.models.groq import Groq
from agno.tools.yfinance import YFinanceTools

os.environ["GROQ_API_KEY"] = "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"

agent = Agent(
    model=Groq(id="openai/gpt-oss-20b"),
    tools=[YFinanceTools(enable_stock_price=True, enable_company_info=True,
                          enable_analyst_recommendations=True, enable_company_news=True)],
    instructions=["Use tables.", "Generate a professional financial report.",
                  "Include price, company info, analyst recs, news.", "Give a concise summary."],
    markdown=True
)

agent.print_response("Generate a detailed report on NVIDIA (NVDA)", stream=True)
