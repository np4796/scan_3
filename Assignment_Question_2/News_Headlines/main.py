import requests
from bs4 import BeautifulSoup

def get_page_content(url):
    headers = {
        "User-Agent": ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                       "AppleWebKit/537.36 (KHTML, like Gecko) "
                       "Chrome/115.0.0.0 Safari/537.36")
    }
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.text
    except Exception as e:
        print(f"Can't get the page. Error: {e}")
        return None

def find_headlines(html):
    soup = BeautifulSoup(html, 'html.parser')
    headlines = soup.find_all('h3', class_='story-card75x1-text')
    if not headlines:
        headlines = soup.find_all('h3')
    return [h.get_text(strip=True) for h in headlines]

def main(url):
    print(f"Getting headlines from {url}...\n")
    
    page = get_page_content(url)
    if not page:
        print("No content found.")
        return
    
    headlines = find_headlines(page)
    if not headlines:
        print("No headlines found.")
        return
    
    print("Latest headlines:\n")
    for h in headlines:
        print("-", h)

if __name__ == "__main__":
    # Example: you can change this URL to scrape other sites with similar structure
    url_to_scrape = "https://www.thehindu.com/news/"
    main(url_to_scrape)
