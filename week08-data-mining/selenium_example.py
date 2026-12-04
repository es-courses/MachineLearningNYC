from selenium import webdriver
from selenium.webdriver.common.by import By 
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

options = webdriver.ChromeOptions()
driver = webdriver.Chrome(options=options)

driver.get("https://www.wikipedia.org/")
print(driver.title)

search = driver.find_element(By.NAME, "search")

search.send_keys("Python")
search.send_keys(Keys.RETURN)

heading = WebDriverWait(driver, 10).until (
    EC.presence_of_element_located((By.ID, "firstHeading"))
)

print("Heading found: ", heading.text)

links = driver.find_elements(By.TAG_NAME, "a")
for link in links:
    print(link.get_attribute("href"))