import requests
from bs4 import BeautifulSoup
r=requests.get('https://example.com')
s=BeautifulSoup(r.text,'html.parser')
print(s.title.string if s.title else 'no title')