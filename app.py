from flask import Flask, render_template_string, request
import requests
from bs4 import BeautifulSoup

app = Flask(__name__)

# Hamara Chota Database
search_database = []

# Crawler: Jo websites ka data save karega
def crawl_website(url):
    try:
        headers = {'User-Agent': 'Mozilla/5.0'}
        response = requests.get(url, headers=headers, timeout=5)
        if response.status_code == 200:
            soup = BeautifulSoup(response.text, 'html.parser')
            title = soup.title.string if soup.title else url
            text_content = soup.get_text(separator=' ', strip=True).lower()
            
            # Database mein duplicate rokne ke liye check
            if not any(page['url'] == url for page in search_database):
                search_database.append({
                    "title": title,
                    "url": url,
                    "content": text_content
                })
    except Exception as e:
        print(f"Error crawling {url}: {e}")

# Shuru mein test karne ke liye 3 websites crawl kar rahe hain
urls_to_index = [
    "https://en.wikipedia.org/wiki/Pakistan",
    "https://en.wikipedia.org/wiki/Video_game",
    "https://en.wikipedia.org/wiki/Motorcycle"
]

print("Websites crawl ho rahi hain, baraye meharbani intazar karein...")
for url in urls_to_index:
    crawl_website(url)
print("Crawling Mukammal! Search engine tayyar hai.")

# HTML/CSS UI Template (Google jaisa clean design)
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Apna Search Engine</title>
    <style>
        body { font-family: Arial, sans-serif; margin: 0; padding: 0; background-color: #f8f9fa; text-align: center; }
        .search-container { margin-top: 100px; }
        h1 { color: #4285f4; font-size: 50px; margin-bottom: 20px; font-weight: bold; }
        h1 span:nth-child(2) { color: #ea4335; }
        h1 span:nth-child(3) { color: #fbbc05; }
        h1 span:nth-child(4) { color: #4285f4; }
        h1 span:nth-child(5) { color: #34a853; }
        h1 span:nth-child(6) { color: #ea4335; }
        input[type="text"] { width: 500px; padding: 15px; font-size: 16px; border: 1px solid #dfe1e5; border-radius: 24px; outline: none; box-shadow: 0 1px 6px rgba(32,33,36,0.28); }
        input[type="submit"] { margin-top: 20px; padding: 10px 20px; font-size: 15px; background-color: #f8f9fa; border: 1px solid #f8f9fa; border-radius: 4px; cursor: pointer; color: #3c4043; }
        input[type="submit"]:hover { border: 1px solid #c6c6c6; color: #000; }
        .results { text-align: left; width: 600px; margin: 30px auto; }
        .result-item { margin-bottom: 25px; }
        .result-item a { color: #1a0dab; font-size: 20px; text-decoration: none; }
        .result-item a:hover { text-decoration: underline; }
        .result-url { color: #006621; font-size: 14px; margin: 2px 0; }
    </style>
</head>
<body>

    <div class="search-container">
        <h1><span>A</span><span>p</span><span>n</span><span>a</span><span>S</span><span>e</span></h1>
        <form method="GET" action="/">
            <input type="text" name="q" placeholder="Kuch bhi search karein..." value="{{ query }}">
            <br>
            <input type="submit" value="Search">
        </form>
    </div>

    {% if query %}
        <div class="results">
            <h3>Results for "{{ query }}":</h3>
            {% if results %}
                {% for r in results %}
                    <div class="result-item">
                        <a href="{{ r.url }}" target="_blank">{{ r.title }}</a>
                        <div class="result-url">{{ r.url }}</div>
                    </div>
                {% endfor %}
            {% else %}
                <p>Koi result nahi mila. Kuch aur search karein!</p>
            {% endif %}
        </div>
    {% endif %}

</body>
</html>
"""

@app.route('/', methods=['GET'])
def home():
    query = request.args.get('q', '').strip().lower()
    results = []
    
    if query:
        for page in search_database:
            if query in page["content"]:
                results.append(page)
                
    return render_template_string(HTML_TEMPLATE, query=request.args.get('q', ''), results=results)

if __name__ == '__main__':
    app.run(debug=True)