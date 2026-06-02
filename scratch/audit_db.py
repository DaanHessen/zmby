import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "world_data.sqlite")
conn = sqlite3.connect(DB_PATH)
cursor = conn.cursor()

# Get ALL rows, sorted by population (low, medium, high)
cursor.execute("""
    SELECT country_code, name, population, median_age, 
           life_expectancy_male, life_expectancy_female,
           avg_height_male_cm, avg_height_female_cm,
           avg_weight_male_kg, avg_weight_female_kg,
           urban_population_pct, birth_rate, death_rate
    FROM country_demographics 
    ORDER BY population DESC
""")

cols = ["CC", "Name", "Pop", "MedAge", "LifeM", "LifeF", "HgtM", "HgtF", "WgtM", "WgtF", "Urban%", "Birth", "Death"]

rows = cursor.fetchall()

print(f"{'CC':<4} {'Name':<30} {'Pop':>12} {'MedAge':>7} {'LifeM':>6} {'LifeF':>6} {'HgtM':>6} {'HgtF':>6} {'WgtM':>6} {'WgtF':>6} {'Urb%':>6} {'Birth':>6} {'Death':>6}")
print("=" * 150)

for row in rows:
    cc, name, pop, med, lm, lf, hm, hf, wm, wf, urb, br, dr = row
    # Flag suspicious values
    flags = []
    if lm and lf and lm > lf: flags.append("LifeM>LifeF!")
    if hm and hf and hm < hf: flags.append("HgtM<HgtF!")
    if wm and wf and wm < wf: flags.append("WgtM<WgtF!")
    if med and med < 10: flags.append("MedAge<10!")
    if med and med > 55: flags.append("MedAge>55!")
    if lm and lm < 45: flags.append("LifeM<45!")
    if lm and lm > 85: flags.append("LifeM>85!")
    if hm and hm < 155: flags.append("HgtM<155!")
    if hm and hm > 190: flags.append("HgtM>190!")
    if wm and wm < 50: flags.append("WgtM<50!")
    if wm and wm > 100: flags.append("WgtM>100!")
    if urb and urb > 100: flags.append("Urb>100!")
    if urb and urb < 5: flags.append("Urb<5!")
    if pop and pop < 100: flags.append("TinyPop!")
    if br and br > 50: flags.append("BirthRate>50!")
    if dr and dr > 25: flags.append("DeathRate>25!")
    
    flag_str = " *** " + ", ".join(flags) if flags else ""
    
    try:
        print(f"{cc:<4} {name:<30} {pop:>12,} {med:>7.1f} {lm:>6.1f} {lf:>6.1f} {hm:>6.1f} {hf:>6.1f} {wm:>6.1f} {wf:>6.1f} {urb:>6.1f} {br:>6.1f} {dr:>6.1f}{flag_str}")
    except Exception:
        print(f"{cc:<4} {name:<30} ERROR PRINTING")

print(f"\n\nTotal: {len(rows)} countries")

# Summary of flagged issues
print("\n\n=== FLAGGED ISSUES ===")
cursor.execute("SELECT country_code, name, life_expectancy_male, life_expectancy_female FROM country_demographics WHERE life_expectancy_male > life_expectancy_female")
bad = cursor.fetchall()
if bad:
    print(f"\nMale life expectancy > Female ({len(bad)} countries):")
    for r in bad: print(f"  {r[0]} {r[1]}: M={r[2]}, F={r[3]}")

cursor.execute("SELECT country_code, name, avg_height_male_cm, avg_height_female_cm FROM country_demographics WHERE avg_height_male_cm < avg_height_female_cm")
bad = cursor.fetchall()
if bad:
    print(f"\nMale height < Female height ({len(bad)} countries):")
    for r in bad: print(f"  {r[0]} {r[1]}: M={r[2]}, F={r[3]}")

cursor.execute("SELECT country_code, name, avg_weight_male_kg, avg_weight_female_kg FROM country_demographics WHERE avg_weight_male_kg < avg_weight_female_kg")
bad = cursor.fetchall()
if bad:
    print(f"\nMale weight < Female weight ({len(bad)} countries):")
    for r in bad: print(f"  {r[0]} {r[1]}: M={r[2]}, F={r[3]}")

cursor.execute("SELECT country_code, name, population FROM country_demographics WHERE population < 1000")
bad = cursor.fetchall()
if bad:
    print(f"\nTiny populations < 1000 ({len(bad)} countries):")
    for r in bad: print(f"  {r[0]} {r[1]}: pop={r[2]}")

cursor.execute("SELECT country_code, name, median_age, life_expectancy_male FROM country_demographics WHERE median_age > life_expectancy_male * 0.7")
bad = cursor.fetchall()
if bad:
    print(f"\nMedian age suspiciously close to life expectancy ({len(bad)} countries):")
    for r in bad: print(f"  {r[0]} {r[1]}: median={r[2]}, lifeM={r[3]}")

cursor.execute("SELECT country_code, name, urban_population_pct FROM country_demographics WHERE urban_population_pct > 99")
bad = cursor.fetchall()
if bad:
    print(f"\nUrban > 99% ({len(bad)} countries):")
    for r in bad: print(f"  {r[0]} {r[1]}: urban={r[2]}%")

cursor.execute("SELECT country_code, name, birth_rate, death_rate FROM country_demographics WHERE death_rate > birth_rate * 2")
bad = cursor.fetchall()
if bad:
    print(f"\nDeath rate more than 2x birth rate ({len(bad)} countries):")
    for r in bad: print(f"  {r[0]} {r[1]}: birth={r[2]}, death={r[3]}")

# Check for duplicate-looking fallback values
print("\n=== FALLBACK DETECTION ===")
for col, label in [("life_expectancy_male", "LifeM"), ("life_expectancy_female", "LifeF"), ("urban_population_pct", "Urban%")]:
    cursor.execute(f"SELECT {col}, COUNT(*) as cnt FROM country_demographics GROUP BY {col} HAVING cnt >= 5 ORDER BY cnt DESC LIMIT 5")
    clusters = cursor.fetchall()
    if clusters:
        print(f"\n{label} - most common values (possible fallbacks):")
        for val, cnt in clusters:
            print(f"  {val}: {cnt} countries")

conn.close()
