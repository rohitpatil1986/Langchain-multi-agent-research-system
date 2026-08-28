from src.tools.tools import web_search, scrap_url
from rich import print

#result = web_search("Latest advancements in AI research")

result = scrap_url.invoke("https://today.ucsd.edu/story/nine-breakthroughs-made-possible-by-ai")

print(result)