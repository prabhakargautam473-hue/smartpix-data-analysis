from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver = webdriver.Chrome()
driver.get("https://www.google.com")
time.sleep(4)

user = driver.find_element(By.NAME, "q")
user.send_keys("youtube")
user.send_keys(Keys.ENTER)
time.sleep(20)
link=driver.find_element(by=By.XPATH,value="//a/h3")
link.click()
time.sleep(5)





