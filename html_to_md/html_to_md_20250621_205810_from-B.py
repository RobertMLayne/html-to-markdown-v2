import requests
from markdownify import markdownify

url = "https://www.tampermonkey.net/documentation.php"
response = requests.get(url)
markdown_content = markdownify(response.text)

with open("output.md", "w", encoding="utf-8") as file:
    file.write(markdown_content)
