# letecka_preprava.py
# lety.csv
#LH123	Viedeň	Berlín	150	"Airbus A320"
#BA456	Londýn	Paríž	200	Airbus A320
# AF789	Praha	Rím	180	Boeing 737
# KL101	Amsterdam	Madrid	220	Boeing 737
# LX202	Ženeva	Brusel	170	Boeing 737

# 1. Vytvorenie letov pomocou namedtuple nazov Let a atributy cislo, odlet, ciel, pocet_pasazierov

# 2. Prevod na dataclass, pridanie typu lietadla

#print(zoznam)
# 3. Uloženie do Excelu (openpyxl)

# precitaj vsetky riadky a zapis ich do postgre databazy, predtym vytvor tabulku letov
# 4. Uloženie do Postgre (psycopg2)



# 5. spocitaj pocet pasazierov celkovo pomocou sql a cez python

#6. vypis vsetky lety do Pariza a kolko ich je cez sql a python 

# 1. Vytvorenie letov pomocou namedtuple nazov Let a atributy cislo, odlet, ciel, pocet_pasazierov
from collections import namedtuple
from dataclasses import dataclass
import csv
from openpyxl import Workbook,load_workbook
import psycopg2
from dotenv import load_dotenv

import argparse
import os

load_dotenv()

password = os.getenv("DB_PASSWORD")

parser = argparse.ArgumentParser(description="Letova prevadzka skript")
parser.add_argument("--input_file", help="zdrojovy subor csv")
parser.add_argument("--format",choices=["csv","json","xml"],required=True)


args = parser.parse_args()

from rich import print

print("[bold green]Ahoj![/bold green] Toto je [blue]farebný[/blue] výstup.")

print(f"{args.input_file}")

from time import sleep
from rich.progress import track

for krok in track(range(10), description="Spracovávam..."):
    sleep(0.3)

 
Let = namedtuple("Let", ["cislo", "odlet", "ciel", "pocet_pasazierov"])
 
let1 = Let("LH123", "Vieden", "Berlin", 150)
let2 = Let("BA456", "Londyn", "Pariz", 200)
let3 = Let("AF789", "Praha", "Rim", 180)
let4 = Let("KL101", "Amsterdam", "Madrid", 220)
let5 = Let("LX202", "Zeneva", "Brusel", 170)
# 2. Prevod na dataclass, pridanie typu lietadla
#print(zoznam)
 
@dataclass
class Let:
    cislo: str
    odlet: str
    ciel: str
    pocet_pasazierov: int
    typ_lietadla: str
 
 
lety = []
 
with open("lety.csv" if not args.input_file else args.input_file, "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
 
    for x in reader:
        let = Let(
            x["Cislo"],
            x["Odlet"],
            x["Ciel"],
            int(x["Pocet pasazierov"]),
            x["Typ lietadla"]
)
 
        lety.append(let)
 

 
# 3. Uloženie do Excelu (openpyxl)
wb = Workbook()
ws = wb.active
ws.title = "Lety"
 
ws.append(["Cislo letu", "Odlet", "Ciel", "Pocet pasazierov", "Typ lietadla"])
 
for let in lety:
    ws.append([
        let.cislo,
        let.odlet,
        let.ciel,
        let.pocet_pasazierov,
        let.typ_lietadla
    ])
 
wb.save("lety.xlsx")
 
# precitaj vsetky riadky a zapis ich do postgre databazy, predtym vytvor tabulku letov
# 4. Uloženie do Postgre (psycopg2)

 
conn = psycopg2.connect(
    host="localhost",
    database="postgres",
    user="postgres",
    password=password
)
 
cur = conn.cursor()
 
cur.execute("""
    CREATE TABLE IF NOT EXISTS lety (
        id SERIAL PRIMARY KEY,
        cislo VARCHAR(20),
        odlet VARCHAR(100),
        ciel VARCHAR(100),
        pocet_pasazierov INTEGER,
        typ_lietadla VARCHAR(100)
    )
""")
 
data = []
 
for riadok in ws.values:
    data.append(riadok)
 
data = data[1:]

cur.execute("delete from lety")

cur.executemany("""
    INSERT INTO lety (cislo, odlet, ciel, pocet_pasazierov, typ_lietadla)
    VALUES (%s, %s, %s, %s, %s)
""", data)
 
conn.commit()
# 5. spocitaj pocet pasazierov celkovo pomocou sql a cez python
cur.execute("""SELECT SUM(pocet_pasazierov)FROM lety""")
print(f"Celkovy pocet pasazierov: {cur.fetchone()[0]}")

print(f"Pocet pasazierov je {sum([x[3] for x in data])}")

#6. vypis vsetky lety do Pariza a kolko ich je cez sql a python
cur.execute("""
    SELECT count(*) FROM lety
    WHERE ciel = 'Paríž'
""")
vysledky = cur.fetchone()
print(f"Pocet letov do Pariza: {vysledky[0]}")

print(f"Pocet letov do Pariza: {len([x for x in data if x[2]=='Paríž'])}")
 