from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
import time

service = Service()
driver = webdriver.Chrome(service=service)

driver.get("https://www.google.com")

time.sleep(2)

search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("Selenium testing")
search_box.send_keys(Keys.RETURN)

time.sleep(3)

driver.back()

time.sleep(2)

lucky_button = driver.find_element(By.NAME, "btnI")
lucky_button.click()

time.sleep(3)

driver.quit()
