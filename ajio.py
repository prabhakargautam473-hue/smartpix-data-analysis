from selenium import webdriver
from selenium.webdriver.chrome.service import Service

driver = webdriver.Chrome()
driver.get("https://www.ajio.com/s/conditioner-5260-44721")
old_height=driver.execute_script("return document.body.scrollHeight")
while True:
     driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
     new_height=driver.execute_script("return document.body.scrollHeight")
     if new_height==old_height:
         break
     old_height=new_height

html=driver.page_source
with open("ajio.html","w",encoding="utf-8") as f:
    f.write(html)