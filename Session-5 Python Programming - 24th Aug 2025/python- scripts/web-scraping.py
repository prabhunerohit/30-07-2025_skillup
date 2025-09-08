import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin

url = "https://learn.microsoft.com/en-us/windows/apps/get-started/sign-up"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

for link in soup.find_all('a', href=True):
    full_url = urljoin(url, link['href'])
    print(full_url)