from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

driver = webdriver.Edge()

driver.get("https://www.wikipedia.org")

time.sleep(2)

campo = driver.find_element(By.NAME, "search")

campo.send_keys("Quality Assurance")
campo.send_keys(Keys.RETURN)

time.sleep(5)

driver.quit()
