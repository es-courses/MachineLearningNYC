from selenium import webdriver 
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time

options = Options() 

driver = webdriver.Chrome(options=options)

url = "https://www.trustpilot.com/review/www.speedex.gr?page=1"

driver.get(url) 
time.sleep(4)

reviews_list = driver.find_element(By.XPATH, ".//div[@data-reviews-list-start='true']")
reviews = reviews_list.find_elements(By.TAG_NAME, "article")
time.sleep(2)

print(len(reviews))

for review in reviews:
    try:
        title_tag = review.find_element(By.XPATH, ".//h2[@data-service-review-title-typography='true']")
        title = title_tag.text
        print(title)
    except:
        print("problem with row")


