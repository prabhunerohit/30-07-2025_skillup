import requests
from bs4 import BeautifulSoup

url = "https://learn.microsoft.com/en-us/windows/apps/get-started/sign-up"
response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

for link in soup.find_all('a', href=True):
    print(link['href'])

