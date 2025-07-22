from google.adk.agents import Agent, LoopAgent, SequentialAgent
from google.adk.tools import agent_tool
from google.adk.tools import google_search

from . import tools

wiki_agent = Agent(
    model="gemini-2.0-flash-001",
    name="WikiAgent",
    description="Agent that retrieves factual background information about the company that are not time-sensitive data",
    instruction="""
        Your task is to retrieve factual background information about the company that is not time-sensitive.
        Make sure the information is general and historical, such as founding date, headquarters, industry, and key people.
        Your output must include a summary and the source URL(s) where the information was found.
        """,
    tools=[tools.wikipedia_search],
)

news_agent = Agent(
    model="gemini-2.0-flash-001",
    name="NewsSearchAgent",
    description="Agent that retrieves for recent news and current developments about the company", 
    instruction="""
        Your task is to provide recent and relevant news about the company using Yahoo News given ticker.
    """,
    tools=[tools.adk_ynews_tool],
)

research_agent = Agent(
    model="gemini-2.0-flash-001",
    name="ScientificResearchAgent",
    description="Agent that answers queries about scientific or research papers", 
    instruction="""
        Your task is to use arxiv tool to check for research papers done by authors.
    """,
    tools=[tools.adk_arxiv_tool],
)

profile_agent = Agent(
    name="company_profile_agent",
    model="gemini-2.0-flash-001",
    description="Agent that answers about the company and its people, work, and research papers",
    instruction="""
        Your task is to answer questions about a company by selecting the appropriate tool based on the nature of the question.

        Use the Wikipedia agent if the question is about background information (e.g., what the company does, when it was founded, where it's located, who leads it).
        Use the News agent if the question involves current events, news, or recent developments (e.g., layoffs, product launches, controversies).
        Use research agent if the question involves scientific or research papers
        For every answer:
        - Keep the response grounded by always including the source URL(s) if available.
        - Do not fabricate any facts. Only use information retrieved from the agents.

        """,
    tools=[agent_tool.AgentTool(agent=wiki_agent), 
           agent_tool.AgentTool(agent=news_agent),
           agent_tool.AgentTool(agent=research_agent)],
    output_key="current_answer"
)

google_search_agent = Agent(
    model="gemini-2.0-flash-001",
    name="GoogleSearchAgent",
    description="Agent that answers queries using google search", 
    instruction="""
        Your task is to answer query using google search.
    """,
    tools=[google_search],
)

critic_agent_in_loop = Agent(
    name="CriticAgent",
    model="gemini-2.0-flash-001",
    instruction=f"""
        You are an evaluator. Your task is to check if the provided answer clearly and fully addresses the user's question.
        **Evaluation Criteria:**
        The answer must be direct, understandable, and relevant to the user's question.
        If the answer includes refusal phrases like:
        "I’m sorry..."
        "I cannot fulfill this request"
        "The tools do not support..."
        "No relevant information"
        "Unfortunately..."
        ... then it is considered **incomplete**, even if politely worded.
        
        Output one of the following **exactly**:
        “critic: question was answered” Or a **critic: brief reason** why the answer is incomplete
        
        ### Examples:
        **Question:** What is the market share of Google?
        **Answer:** I'm sorry, I can't provide that.
        **Output:** critic: Use Google search to check for market share.
        
        **Question:** What is the capital of France?
        **Answer:** The capital of France is Paris.
        **Output:** critic: question was answered
        """,
    description="Reviews the current draft, providing critique if clear improvements are needed, otherwise signals completion.",
    output_key="criticism"
)

refiner_agent_in_loop = Agent(
    name="RefinerAgent",
    model="gemini-2.0-flash-001",
    instruction=f"""You are a Creative Writing Assistant refining a document based on feedback OR exiting the process.

    **Answer:**
    ```
    {{current_answer}}
    ```

    **Critique/Suggestions:**
    ```
    {{criticism}}
    ```
    
    **Task:**
    Analyze the 'Critique/Suggestions'.
    IF the critique is *exactly* "question was answered" or "I am designed to answer questions about companies.":
    You MUST call the 'exit_loop' function. Do not output any text.
    
    ELSE (the critique contains actionable feedback):
    Carefully apply the suggestions and use google search if needed to improve the 'Current Answer'. 
    Output *only* the refined answer text.

    Do not add explanations. Either output the refined answer OR call the exit_loop function.
    """,
    description="Refines the document based on critique, or calls exit_loop if critique indicates completion.",
    tools=[tools.exit_loop, agent_tool.AgentTool(agent=google_search_agent)],
    output_key="current_answer" 
)

refinement_loop = LoopAgent(
    name="RefinementLoop",
    sub_agents=[
        critic_agent_in_loop,
        refiner_agent_in_loop,
    ],
    max_iterations=2
)

root_agent = SequentialAgent(
    name="IterativeSearchPipeline",
    sub_agents=[
        profile_agent, 
        refinement_loop      
    ],
    description="Writes an initial answer to question and then iteratively refines it with critique using an exit tool.",
)
