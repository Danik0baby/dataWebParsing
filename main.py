from bs4 import BeautifulSoup

with open("index.html") as f:
    html = BeautifulSoup(f, "html.parser")
    
names = html.find_all("a", title=True)

price = html.find_all("p", class_ = "price_color")


with open("prices.json", "w") as file:
    for i, c in zip(price, names):
        file.write(c.text + " " + i.text + "\n")