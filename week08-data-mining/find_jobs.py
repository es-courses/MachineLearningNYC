import requests
from bs4 import BeautifulSoup

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                    "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

response = requests.get('https://www.glassdoor.com/Job/greece-java-software-engineer-jobs-SRCH_IL.0,6_IN100_KO7,29.htm',
                        headers=headers)

soup = BeautifulSoup(response.text, "html.parser")

jobs = soup.find_all("a", {"data-test": "job-title"})

for job in jobs:
    print(job.get_text())