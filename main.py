from bs4 import BeautifulSoup

with open("index.html") as f:
    html = BeautifulSoup(f, "html.parser")
    
names = html.find_all("a", title=True)

price = html.find_all("p", class_ = "price_color")

for i, c in zip(price, names):
    
    print(c.text)
    print(i.text)
