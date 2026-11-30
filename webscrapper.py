import requests
from bs4 import BeautifulSoup


HEADER = {
    'User-Agent' : 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/159.0.0.0 Safari/537.36'
}


def get_web_content(url):
    response = requests.get(url=url, headers=HEADER)
    html_doc = response.text

    soup = BeautifulSoup(html_doc, 'html.parser')

    title = soup.title.string if soup.title else 'No Title found'

    if soup.body:
        for item in soup.body(['script', 'img', 'style', 'input']):
            item.decompose()
        text = soup.body.get_text(separator='\n', strip=True)
    else:
        text=''
    return (title + '\n\n' + text)
