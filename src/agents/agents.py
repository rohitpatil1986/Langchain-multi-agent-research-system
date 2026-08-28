from langchain.agents import create_agent
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from src.tools.tools import web_search, scrap_url
import os
from dotenv import load_dotenv

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Model initialization
llm = ChatGoogleGenerativeAI(model="gemini-3.6-flash", google_api_key = GEMINI_API_KEY)

# First agent : Search Agent
def build_search_agent():
    """
    Build a search agent that can perform web searches and scrape URLs.

    Returns:
        Agent: The constructed search agent.
    """

    return create_agent(
        model=llm,
        tools=[web_search],
    )

# Second agent : Reader Agent
def build_reader_agent():
    """
    Build a reading agent that can read content from URLs.

    Returns:
        Agent: The constructed reading agent.
    """

    return create_agent(
        model=llm,
        tools=[scrap_url],
    )

# Writer Chain

writer_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are an expert research writer. Write clear, structured and insightful reports."),
    ("human", """Write a detailed research report on the topic below
    Topic: {topic}

    Research gathered: {research}

    Structure the report as:
    - Introduction
    - Key findings (minimum 3 well explained points)
    - Conclusion
    - Sources (list all the URLs found in the research)

    Be detailed, factual and professional."""),
    ])

writer_chain = writer_prompt | llm | StrOutputParser()

# Critic chain

critic_prompt = ChatPromptTemplate.from_messages([
    ("system", "You are sharp and constructive research critic. Be honest and specific."),
    ("human", """Review the research report below and evaluate it strictly.

    Report:
    {report}

    Respond in this exact format:

    Score: X/10

    Strengths:
    - ...
    - ...

    Areas to improve:
    - ...
    - ...

    One line verdict:
    ...""")
    ])

critic_chain = critic_prompt | llm | StrOutputParser()