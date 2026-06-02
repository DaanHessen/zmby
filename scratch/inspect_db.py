import sqlite3

conn = sqlite3.connect("data/world_data.sqlite")
cursor = conn.cursor()

# List all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in cursor.fetchall()]
print("=== TABLES ===")
for t in tables:
    print(f"  {t}")

# For each table, show schema and row count
for t in tables:
    print(f"\n=== {t} ===")
    cursor.execute(f"PRAGMA table_info({t})")
    cols = cursor.fetchall()
    for c in cols:
        print(f"  Column: {c[1]} ({c[2]})")
    cursor.execute(f"SELECT COUNT(*) FROM {t}")
    print(f"  Row count: {cursor.fetchone()[0]}")

# Show sample data from country_demographics
print("\n=== SAMPLE country_demographics (NL, JP, US, NG, BR) ===")
cursor.execute("SELECT * FROM country_demographics WHERE country_code IN ('NL','JP','US','NG','BR')")
cols = [desc[0] for desc in cursor.description]
print(cols)
for row in cursor.fetchall():
    print(row)

# Show some suspicious rows (e.g. where life_exp is the default 70.0)
print("\n=== ROWS WITH DEFAULT LIFE EXPECTANCY (70.0 male) ===")
cursor.execute("SELECT country_code, name, life_expectancy_male FROM country_demographics WHERE life_expectancy_male = 70.0 LIMIT 10")
for row in cursor.fetchall():
    print(row)

# Check for any non-demographics tables that look like mutable game data
for t in tables:
    if t != "country_demographics":
        print(f"\n=== SAMPLE FROM {t} (first 3 rows) ===")
        cursor.execute(f"SELECT * FROM {t} LIMIT 3")
        cols = [desc[0] for desc in cursor.description]
        print(cols)
        for row in cursor.fetchall():
            print(row)

conn.close()
