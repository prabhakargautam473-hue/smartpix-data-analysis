from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC



driver = webdriver.Chrome()
driver.get("https://www.smartprix.com/mobiles")
time.sleep(2)
driver.find_element(by=By.XPATH,value="//*[@id='app']/main/aside/div/div[5]/div[2]/label[1]/input").click()
time.sleep(2)
driver.find_element(by=By.XPATH,value="//*[@id='app']/main/aside/div/div[5]/div[2]/label[2]/input").click()
time.sleep(2)
old_height=driver.execute_script("return document.body.scrollHeight")
while True:
    driver.find_element(By.CSS_SELECTOR,
                       "#app > main > div:nth-child(1) > div.pg-prf-results-wrap > div > div.sm-load-more").click()
    time.sleep(3)
    new_height=driver.execute_script("return document.body.scrollHeight")
    if new_height==old_height:
        break
    old_height=new_height
html=driver.page_source
with open("smartpix.html","w",encoding="utf-8") as f:
    f.write(html)
