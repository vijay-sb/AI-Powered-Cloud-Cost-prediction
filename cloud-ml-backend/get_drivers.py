import pyodbc
import json

with open('drivers.json', 'w', encoding='utf-8') as f:
    json.dump(pyodbc.drivers(), f)
