from langchain.tools import tool
import requests
from dotenv import load_dotenv
import os
from tavily import TavilyClient
from rich import print
from bs4 import BeautifulSoup
from readability import Document
import trafilatura
import re

load_dotenv()

tavily = TavilyClient(api_key=os.getenv("TAVILY_API_KEY"))

@tool
def web_search(query: str) -> str:
    """
    Perform a web search using the Tavily API.

    Args:
        query (str): The search query.

    Returns:
        str: The search results.
    """

    results = tavily.search(query=query, max_results=5)
    #print(type(results['results']))

    out = []

    for r in results["results"]:
        out.append(f"Title: {r['title']}\nURL: {r['url']}\nSnippet: {r['content'][:300]}\n")

    return "\n---\n".join(out)

@tool
def scrap_url(url: str) -> str:
    """
    Scrape the content of a given URL.

    Args:
        url (str): The URL to scrape.

    Returns:
        str: The scraped content.
    """
    try:
        response = requests.get(url)
        response.raise_for_status()
        html_content = response.text

        # Use BeautifulSoup to parse the HTML
        soup = BeautifulSoup(html_content, 'html.parser')

        # Extract the main content using Readability
        doc = Document(html_content)
        main_content = doc.summary()

        # Clean the text using trafilatura
        cleaned_text = trafilatura.extract(main_content)

        return cleaned_text if cleaned_text else "No content could be extracted."
    except Exception as e:
        return f"An error occurred while scraping the URL: {e}"