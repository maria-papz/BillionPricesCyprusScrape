# Important libraries 
import pandas as pd 
import re
import requests
import time
import xlsxwriter
import urllib.request
import json
import tabula as tb
#import PyPDF2
import pypdf
import warnings
import matplotlib.pyplot as plt
import numpy as np
import pdfplumber
import httpx
import curl_cffi #curl_cffi impersonates Chrome's exact TLS fingerprint and HTTP/2 headers, which bypasses almost all 403 blocks while keeping your code fast

from ast import Try
from lxml import html, etree
from datetime import datetime
from urllib.request import urlopen
from bs4 import BeautifulSoup
from datetime import date, timedelta
from urllib.error import URLError
from tabula import read_pdf
from docx import Document
from curl_cffi import requests as curl_requests #drop-in replacement for standard requests

print("######################################################################################################################")
print("ECOICOP v2")
print("######################################################################################################################")

#================================================================================================================================
# 1.1. SupermarketCy
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("SupermarketCy")
url = "https://www.supermarketcy.com.cy/sifounas-frantzolakia-stroggyla-4tem"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 1.2. Alphamega
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Alphamega")
url = "https://www.alphamega.com.cy/en/groceries/chilled/yoghurt-desserts/plain-yoghurt/zita-super-strained-yoghurt-light-1-kg"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 1.3. METRO
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("METRO - Wolt")
url = "https://wolt.com/en/cyp/nicosia/venue/metro-express-aglantzia/saint-nicholas-natural-mineral-water-6x1-5l-itemid-b2b74d4d98d5c3e2ecf859b9"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 2. Stephanis
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Stephanis")
url = "https://www.stephanis.com.cy/en/products/418073"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 3. Vangelis Tavern
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Vangelis Tavern")
url = "https://vangelistavern.com/el/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 4. Vlachos Tavern
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Vlachos Tavern")
url = "https://vlachostavern.com/menu"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 5. Oasis Tavern
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Oasis Fish Tavern")
url = "https://oasisfishtavern.com/menu"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 6. Plaka Tavern
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Plaka Tavern")
url = "https://plakataverncy.com/menu"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 7. Moto Race
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Moto Race")
url = "https://www.motorace.com.cy/ktm-sx-e-1-20-factory-edition.html"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 8. Famous Sports
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Famous Sports")
url = "https://www.famousports.com/en/products/adidas-mens-kit-small-logo-t-shirt-kx1284?option_variant_id=19726"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 9. Constantinou Jewels
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Constantinou Jewels")
url = "https://constantinou-jewels.com/en/shop-2/jewellery/women/female-trifuren-cross/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 10. Remedy
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Remedy")
url = "https://remedy.com.cy/product/tonimer-normal-spray-125ml/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 11. Parga
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Parga")
url = "https://www.parga.com.cy/el/grafiki-uli-analosima/-mixaniko-moluvi-05-lila-xroma-114446#sthash.QQDkSC0Z.83AJ7kBx.dpbs"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 12. Intercity Buses
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Intercity Buses: https://intercity-buses.com/ticket-prices-2/")
url = "https://intercity-buses.com/ticket-prices-2/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 13. 24evexia
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("24 evexia")
url = "https://www.24evexia.com/product/throat-syrup-thyme-hoarseness-pharmacy-farmakeio/?v=471c1f3fc1dd"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 14. Public
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Public")
url = "https://www.public.cy/public/v1/mm/productPage?sku=1693788&locale=el"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 16.1. EOA Nicosia (https://ndlgo.org.cy/)
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Water EOA Nicosia")
url1 = "https://ndlgo.org.cy/water-supply/water-fees-wbn/"

## without headers 
response_0 = requests.get(url1)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url1, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url1, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url1, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)
print("----------------------------------------------------------------------------------------------------------------------")
print("Sewerage EOA Nicosia")
url2 = "https://ndlgo.org.cy/sewage/sewer-fees/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url2, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url2, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url2, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 15. Premier Laundry
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Premier Laundry: https://premierlaundry.com.cy/wash-dry-fold/")
url_html = "https://premierlaundry.com.cy/wash-dry-fold/"

## without headers 
response_0 = requests.get(url_html)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url_html, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url_html, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url_html, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url_html)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url_html, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url_html, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url_html, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url_html, headers = header_3, impersonate = "chrome120")
print(response_33)

#------------------------------------------------------------------------------------------------------------------------------------
print("Premier Laundry: https://premierlaundry.com.cy/wp-json/premier-laundry/v1/catalogue")
url_json = "https://premierlaundry.com.cy/wp-json/premier-laundry/v1/catalogue"

## without headers 
response_0 = requests.get(url_json)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url_json, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url_json, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url_json, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url_json)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url_json, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url_json, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url_json, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url_json, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 16.2. EOA Larnaca (https://eoal.org.cy/)
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Water EOA Larnaca")
url1 = "https://eoal.org.cy/exypiretisi/teli/teli-chrisis-nerou/"

## without headers 
response_0 = requests.get(url1)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url1, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url1, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url1, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

print("----------------------------------------------------------------------------------------------------------------------")
print("Sewerage EOA Larnaca")
url2 = "https://eoal.org.cy/exypiretisi/teli/apocheteftika-teli/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url2, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url2, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url2, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#================================================================================================================================
# 16.3. EOA Limassol (https://eoalemesos.org.cy/)
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Water & Sewerage EOA Limassol")
url1 = "https://eoalemesos.org.cy/el/fees"

## without headers 
response_0 = requests.get(url1)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url1, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url1, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url1, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#################################################################################################################################
# A.1. Brilliance Jewellery
#################################################################################################################################
print("----------------------------------------------------------------------------------------------------------------------")
print("Brilliance Jewellery")
url = "https://brilliancejewellery.com.cy/product/stainless-steel-vancleef-bracelet-10/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

#################################################################################################################################
# A.2. Procopiou Medishop
#################################################################################################################################
print("----------------------------------------------------------------------------------------------------------------------")
print("Procopiou Medishop")
url = "https://www.procopioumedishop.com/product/nebuliser-gem"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

"""
#================================================================================================================================
# Wolt
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Wolt")
url = "https://wolt.com/en/cyp/nicosia/restaurant/kfc-aglantzia/twister-itemid-692eae75bc0a1e597836f510"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)

'''
### *Wolt*

## What this does:
## 1. Pretends to be a Chrome browser by using a browser-like User-Agent header (so it doesn’t look like a bot).
## 2. If the site says 429 Too Many Requests, it waits 5 seconds, then retries (up to 5 times).
## 3. If it succeeds (status code 200), it returns the page HTML.

url = "https://wolt.com/en/cyp/nicosia/restaurant/kfc-aglantzia/twister-itemid-68f9dd086496eabe82f09052"

# Custom headers to mimic a real browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

def fetch_url(url, headers, retries=10, delay=10):
    
    # Tries to fetch a URL with retries in case of 429 Too Many Requests 
    for attempt in range(1, retries + 1):
        response = requests.get(url, headers=headers)
        
        if response.status_code == 200:
            print("Success on attempt", attempt)
            return response.text
        
        elif response.status_code == 429:
            print(f"429 Too Many Requests. Waiting {delay} seconds before retry {attempt}/{retries}...")
            time.sleep(delay)
        else:
            print(f"Failed with status {response.status_code}")
            return None
    
    print("Max retries reached. Could not fetch the page.")
    return None

# Run it
html_content = fetch_url(url, headers)

# Preview the first 500 characters if successful
if html_content:
    print(html_content[:500])
'''
#================================================================================================================================
# Larnaca Driving School
#================================================================================================================================
print("----------------------------------------------------------------------------------------------------------------------")
print("Larnaca Driving School")
url = "https://larnacadrivingschool.com/el/"

## without headers 
response_0 = requests.get(url)
print(response_0)

## with headers 
header_1 = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0.0.0 Safari/537.36',}
response_1 = requests.get(url, headers = header_1)
print(response_1)

header_2 = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36'}
response_2 = requests.get(url, headers = header_2)
print(response_2)

header_3 = {"User-Agent": "Mozilla/5.0"}
response_3 = requests.get(url, headers = header_3)
print(response_3)

#with httpx.Client(headers = header_3) as client:
#    response_4 = client.get(url)
#print(response_4)

print("curl_cffi impersonation")
response_00 = curl_requests.get(url, impersonate = "chrome120") 
print(response_00)

response_11 = curl_requests.get(url, headers = header_1, impersonate = "chrome120")
print(response_11)

response_22 = curl_requests.get(url, headers = header_2, impersonate = "chrome120")
print(response_22)

response_33 = curl_requests.get(url, headers = header_3, impersonate = "chrome120")
print(response_33)
"""
