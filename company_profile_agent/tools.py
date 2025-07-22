from google.adk.tools.langchain_tool import LangchainTool
from google.adk.tools.tool_context import ToolContext
from langchain_community.tools import WikipediaQueryRun
from langchain_community.utilities import WikipediaAPIWrapper
from langchain_community.utilities import ArxivAPIWrapper
from langchain_community.tools.yahoo_finance_news import YahooFinanceNewsTool

wikipedia = WikipediaQueryRun(api_wrapper=WikipediaAPIWrapper())
adk_arxiv_tool = LangchainTool(ArxivAPIWrapper())
adk_ynews_tool = LangchainTool(YahooFinanceNewsTool())

def wikipedia_search(query: str) -> str:
    """ Useful for answering questions about companies
    """
    return wikipedia.run(query)

def exit_loop(tool_context: ToolContext):
  """Call this function ONLY when the critique indicates no further changes are needed, signaling the iterative process should end."""
  print(f"  [Tool Call] exit_loop triggered by {tool_context.agent_name}")
  tool_context.actions.escalate = True
  # Return empty dict as tools should typically return JSON-serializable output
  return {}