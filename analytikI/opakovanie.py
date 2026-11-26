# OPAKOVANIE – Zadania

# # 1. Nájdite viaceré spôsoby, ako vypísať "hello there" 7-krát.
# #    (Použite aspoň for cyklus, while cyklus, rekurziu, list comprehension alebo iný spôsob.)
sprava = "hello there"

for i in range(7):
    print(sprava,end=" ")

print("hello there "*7)

print()
# # 2. Vytvorte z premennej vals n-ticu (tuple) unikátnych hodnôt.

vals = [1, 1, 1, 2, 2, 3, 3, 4, 5, 5, 5, 5, 6, 7, 8, 9, 10]

unikatne = tuple(set(vals))
print(unikatne)

# # 4. Stiahnite JSON zo stránky a vypíšte všetky emaily používateľov.
# #    URL: https://jsonplaceholder.typicode.com/users
import requests
import csv

with open("priklad.csv","r",encoding="utf-8") as f:
    reader = csv.reader(f)
    reader.__next__()
    for x in reader:
        print(x)


with open("priklad2.csv","w",encoding="utf-8") as f:
    f.writelines([f"{x['email']}\n" for x in  requests.get("https://jsonplaceholder.typicode.com/users").json()])


# 5. Práca so zoznamom miest:

cities = [
    {"id": 1, "name": "Bratislava", "population": 432000},
    {"id": 2, "name": "Budapest", "population": 1759000},
    {"id": 3, "name": "Prague", "population": 1280000},
    {"id": 4, "name": "Warsaw", "population": 1748000},
    {"id": 5, "name": "Los Angeles", "population": 3971000},
    {"id": 6, "name": "Edinburgh", "population": 464000},
    {"id": 7, "name": "Berlin", "population": 3671000},
    {"id": 8, "name": "Tokyo", "population": 14000000},
    {"id": 9, "name": "New York", "population": 8419600},
    {"id": 10, "name": "Sydney", "population": 5312163},
    {"id": 11, "name": "Mumbai", "population": 20411000},
    {"id": 12, "name": "Cairo", "population": 10220000},
    {"id": 13, "name": "Seoul", "population": 9733509},
    {"id": 14, "name": "London", "population": 8982000},
    {"id": 15, "name": "Moscow", "population": 11920000},
    {"id": 16, "name": "Bangkok", "population": 10539000},
    {"id": 17, "name": "Toronto", "population": 2930000}
]

cities.sort(key=lambda x : x['name'])

print(cities)

print()

# Úlohy:
# a) Vypíšte prvých 5 miest.
print([x['name'] for x in cities[:5]])

for city in cities[:5]:
    print(f'{city["name"]} - {city["population"]}')

# b) Vypíšte posledných 5 miest.
print([x['name'] for x in cities[-5:]])

for city in cities[-5:]:
    print(f'{city["name"]} - {city["population"]}')

# c) Nájdite mesto s najväčším počtom obyvateľov.

print(max(cities,key=lambda x: x['population']))


# d) Nájdite mesto s najmenším počtom obyvateľov.
print(min(cities,key=lambda x: x['population']))

# e) Vyfiltrujte mestá, ktoré majú menej ako 1 milión obyvateľov.
mesta_pod_milion = [city['name'] for city in cities if city["population"] < 1_000_000]
print(mesta_pod_milion)

print