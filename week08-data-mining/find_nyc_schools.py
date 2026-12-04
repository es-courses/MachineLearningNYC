import requests 
from bs4 import BeautifulSoup 


response = requests.get('https://www.nyc.gr/en/schools-nyc/')

soup = BeautifulSoup(response.text, "html.parser")

schools = soup.find_all("div", {"class": "sxolh-title"})

for school in schools:
    print(school.get_text())