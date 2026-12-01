# Szakdolgozat – SQL Kardinalitás-becslés

Szintetikus adathalmaz-előállító pipeline SQLite adatbázison (`property_database.db` – `A`, `B`, `C` táblák) gépi tanulási modellek tanításához.

## Fájlok
- `generator.py` – 5000 darab SQL lekérdezést (`SELECT` / `JOIN` + `WHERE`) generál a `querys.txt` fájlba.
- `project.py` – A lekérdezéseket 11 elemű vektorokká alakítja (táblák, hashelt attribútumok, joinok), lekéri a valós `COUNT(*)` értékeket, és elmenti a `dataset.csv` fájlba (`vector,real_count`).
- `property_database.db` – Ingatlanhirdetési SQLite adatbázis.
- `querys.txt` – A generált 5000 SQL lekérdezés.
- `dataset.csv` – A tanításhoz használt adathalmaz a vektorokkal és a valós darabszámokkal (`real_count`).
- `dt_model.py` - Döntési fa alapmodell szkript ami a dataset.csv-t használja.
