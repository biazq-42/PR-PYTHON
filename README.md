# Proiect Python – Web Scraper + Catalog Articole

## Descriere
Acest proiect demonstrează utilizarea limbajului Python folosind concepte studiate la curs:
- module și structurarea codului
- programare orientată pe obiect (OOP)
- cereri HTTP cu requests
- parsing HTML cu BeautifulSoup
- salvare date în format JSON
- rulare din linia de comandă (CLI)

Proiectul extrage articole de pe:
- Wikipedia (heading-uri)
- Hacker News (titluri)

și le salvează local într-un fișier JSON.

## Structura
- main.py – punctul de intrare
- scraper.py – logica de web scraping
- models.py – clasa Article (OOP)
- storage.py – citire/scriere JSON
- data.json – fișier generat automat

## Instalare dependențe
pip install requests beautifulsoup4

## Rulare
python main.py fetch wiki https://ro.wikipedia.org/wiki/Python 10
python main.py fetch hn 15
python main.py list
python main.py filter python
