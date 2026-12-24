from bs4 import BeautifulSoup
import pandas as pd


with open("smartpix.html","r",encoding="utf-8") as f:
    html=f.read()

soup=BeautifulSoup(html,"lxml")
print(soup.prettify())

item=soup.find_all("div",class_="sm-product has-tag has-features has-actions")
mobile_name=[]
rating=[]
price=[]
sim=[]
processor=[]
ram=[]
battery=[]
display=[]
memory_card=[]
camera=[]
os=[]

for i in item:
     mobile_name.append(i.find("h2").text)
     try:
       rating.append(i.find("div",class_="score rank-2-bg").find("b").text)
     except:
        rating.append(0)
     price.append(i.find("span",class_="price").text)
     try:
      sim.append(i.find("ul",class_="sm-feat specs").find_all("li")[0])
     except:
         sim.append(0)
     try:
         processor.append(i.find("ul", class_="sm-feat specs").find_all("li")[1])
     except:
         processor.append(0)
     try:
         ram.append(i.find("ul", class_="sm-feat specs").find_all("li")[2])
     except:
         ram.append(0)
     try:
         battery.append(i.find("ul", class_="sm-feat specs").find_all("li")[3])
     except:
         battery.append(0)
     try:
         display.append(i.find("ul", class_="sm-feat specs").find_all("li")[4])
     except:
         display.append(0)
     try:
         camera.append(i.find("ul", class_="sm-feat specs").find_all("li")[5])
     except:
         camera.append(0)
     try:
         memory_card.append(i.find("ul", class_="sm-feat specs").find_all("li")[6])
     except:
         memory_card.append(0)
     try:
         os.append(i.find("ul", class_="sm-feat specs").find_all("li")[7])
     except:
         os.append(0)

df=pd.DataFrame({
    "mobile_name":mobile_name,
    "price":price,
    "rating":rating,
    "sim":sim,
    "processor":processor,
    "ram":ram,
    "battery":battery,
    "display":display,
    "memory_card":memory_card,
    "camera":camera,
    "os":os

})
print(df)




