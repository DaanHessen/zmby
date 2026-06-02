"""
Patch script to fix all identified data quality issues in country_demographics.
Fixes: CAR life expectancy, Taiwan fallbacks, small territory fallbacks, 
       missing median ages, incorrect urban percentages, uninhabited territories.
"""
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "world_data.sqlite")

# ============================================================
# All fixes organized by issue type
# Format: "CC": (median_age, life_m, life_f, urban, birth, death)
# None = keep existing value
# ============================================================

FIXES = {
    # ============================================================
    # CRITICAL: Central African Republic - World Bank returned garbage
    # ============================================================
    "CF": (14.2, 53.3, 56.8, 43.3, 45.4, 13.2),

    # ============================================================
    # CRITICAL: Taiwan - Not in World Bank (political), all fallbacks
    # ============================================================
    "TW": (42.3, 78.0, 84.0, 79.0, 7.0, 8.0),

    # ============================================================
    # Slovakia - median age was calculated by formula, not real
    # ============================================================
    "SK": (41.2, None, None, None, None, None),

    # ============================================================
    # French Overseas Territories - using wrong generic fallbacks
    # ============================================================
    # Réunion: French department, highly urbanized
    "RE": (36.0, 77.0, 84.0, 99.7, 14.5, 5.8),
    # Mayotte: French, but younger population
    "YT": (20.0, 74.0, 79.0, 55.0, 35.0, 3.0),
    # Guadeloupe: French Caribbean
    "GP": (43.0, 76.5, 84.0, 98.4, 10.8, 8.5),
    # Martinique: French Caribbean
    "MQ": (46.0, 77.5, 84.5, 89.4, 9.0, 8.8),
    # French Guiana: French, younger population, more rural
    "GF": (25.0, 76.0, 83.0, 85.0, 24.0, 3.5),
    # Saint Barthélemy: French luxury island
    "BL": (45.0, 80.0, 85.0, 100.0, 9.0, 6.0),
    # Saint Martin (French): French Caribbean
    "MF": (33.0, 77.0, 83.0, 100.0, 14.0, 5.5),
    # Saint Pierre and Miquelon: French, near Canada
    "PM": (48.0, 77.0, 84.0, 90.0, 7.0, 11.0),
    # Wallis and Futuna: French Pacific
    "WF": (32.0, 74.0, 79.0, 0.0, 12.0, 5.5),
    # French Southern Lands: uninhabited research stations
    "TF": (None, None, None, None, None, None),
    # New Caledonia: already has WB data, just fix urban
    "NC": (33.0, None, None, 72.0, None, None),
    # French Polynesia: already good, keep

    # ============================================================
    # British Overseas Territories - using wrong generic fallbacks
    # ============================================================
    # Anguilla: British Caribbean
    "AI": (36.0, 76.0, 81.0, 100.0, 10.5, 5.5),
    # Montserrat: British Caribbean (volcano-affected)
    "MS": (35.0, 73.0, 78.0, 9.0, 10.5, 7.0),
    # Falkland Islands: British, near Argentina
    "FK": (35.0, 78.0, 83.0, 78.0, 10.0, 5.0),
    # British Virgin Islands: already has some WB data
    "VG": (37.0, None, None, 55.0, None, None),
    # Bermuda: already has WB data, keep
    # Cayman Islands: already has WB data, fix urban
    "KY": (40.0, None, None, 100.0, None, None),
    # Turks and Caicos: already has WB data, keep
    # Saint Helena: remote British territory
    "SH": (43.0, 76.0, 81.0, 40.0, 9.5, 8.0),
    # Gibraltar: already has WB data, keep
    # Pitcairn Islands: tiny British territory
    "PN": (None, 76.0, 82.0, 0.0, 0.0, 0.0),
    # British Indian Ocean Territory: military base, no civilians
    "IO": (None, None, None, None, None, None),

    # ============================================================
    # Dutch Territories
    # ============================================================
    # Caribbean Netherlands (Bonaire, Sint Eustatius, Saba)
    "BQ": (35.0, 76.0, 81.0, 80.0, 10.0, 8.0),
    # Curaçao: already has WB data, keep
    # Aruba: already has WB data, keep
    # Sint Maarten: Dutch Caribbean
    "SX": (40.0, 76.0, 81.0, 100.0, 9.0, 6.0),

    # ============================================================
    # Crown Dependencies (British Isles)
    # ============================================================
    # Jersey: similar to UK
    "JE": (39.0, 79.5, 84.0, 31.0, 10.0, 8.5),
    # Guernsey: similar to UK  
    "GG": (40.0, 79.5, 84.0, 29.0, 9.5, 9.0),
    # Isle of Man: similar to UK
    "IM": (40.0, 79.0, 83.0, 52.0, 10.5, 10.5),

    # ============================================================
    # Nordic Territories
    # ============================================================
    # Åland Islands: Finnish territory
    "AX": (43.0, 79.0, 84.0, 35.0, 9.5, 11.0),
    # Svalbard and Jan Mayen: Norwegian Arctic
    "SJ": (None, 80.0, 84.0, 0.0, 0.0, 0.0),
    # Faroe Islands: already has WB data, keep
    # Greenland: already has WB data, fix urban
    "GL": (34.0, None, None, 88.0, None, None),

    # ============================================================  
    # Pacific Island Territories
    # ============================================================
    # Cook Islands: NZ-associated
    "CK": (38.0, 73.0, 77.0, 76.0, 13.0, 9.0),
    # Tokelau: NZ territory
    "TK": (None, 67.0, 71.0, 0.0, 0.0, 0.0),
    # Norfolk Island: Australian territory
    "NF": (None, 78.0, 83.0, 0.0, 0.0, 0.0),
    # Christmas Island: Australian territory
    "CX": (38.0, 78.0, 83.0, 0.0, 0.0, 0.0),
    # Cocos (Keeling) Islands: Australian territory
    "CC": (None, 78.0, 83.0, 0.0, 0.0, 0.0),
    # Niue: NZ-associated
    "NU": (None, 71.0, 76.0, 38.0, 0.0, 0.0),
    # American Samoa: US territory, Polynesian
    "AS": (27.0, 71.0, 76.0, 87.0, 18.0, 5.0),

    # ============================================================
    # Uninhabited / Unpopulated territories - set realistic flags
    # ============================================================
    # Antarctica: research stations only
    "AQ": (None, None, None, 0.0, 0.0, 0.0),
    # Bouvet Island: uninhabited Norwegian island
    "BV": (None, None, None, 0.0, 0.0, 0.0),
    # South Georgia: research station
    "GS": (None, None, None, 0.0, 0.0, 0.0),
    # Heard Island: uninhabited Australian island
    "HM": (None, None, None, 0.0, 0.0, 0.0),
    # US Minor Outlying Islands: mostly uninhabited
    "UM": (None, None, None, 0.0, 0.0, 0.0),

    # ============================================================
    # Other specific fixes spotted in audit
    # ============================================================
    # Western Sahara: disputed territory
    "EH": (28.0, 68.0, 72.0, 87.0, 24.0, 6.0),
    # Vatican City: city-state
    "VA": (None, 76.0, 82.0, 100.0, 0.0, 0.0),
    # San Marino: city-state (life exp looks too high at 84.2/87.1 - real is ~82/86)
    "SM": (45.0, 82.0, 86.0, 97.0, None, None),
    # Kosovo: partially recognized, fix median
    "XK": (31.0, None, None, None, None, None),
    # Sri Lanka: urban = 20% is wrong (real ~18.7, actually this is correct)
    # Monaco: death_rate=23.5 is real (elderly population), keep
    # Nauru: life_m=60 seems low but real for Pacific obesity crisis
    "NR": (27.0, 60.0, 67.0, 100.0, 24.0, 12.0),
}

def main():
    print("=" * 60)
    print("PATCHING COUNTRY DEMOGRAPHICS")
    print("=" * 60)

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    patched = 0
    for cc, (med, lm, lf, urb, br, dr) in FIXES.items():
        # Build dynamic UPDATE query only for non-None fields
        updates = []
        values = []
        if med is not None:
            updates.append("median_age = ?")
            values.append(round(med, 1))
        if lm is not None:
            updates.append("life_expectancy_male = ?")
            values.append(round(lm, 1))
        if lf is not None:
            updates.append("life_expectancy_female = ?")
            values.append(round(lf, 1))
        if urb is not None:
            updates.append("urban_population_pct = ?")
            values.append(round(urb, 1))
        if br is not None:
            updates.append("birth_rate = ?")
            values.append(round(br, 1))
        if dr is not None:
            updates.append("death_rate = ?")
            values.append(round(dr, 1))

        if not updates:
            continue

        values.append(cc)
        sql = f"UPDATE country_demographics SET {', '.join(updates)} WHERE country_code = ?"
        cursor.execute(sql, values)
        
        if cursor.rowcount > 0:
            patched += 1
            print(f"  Patched {cc}")
        else:
            print(f"  WARNING: {cc} not found in database!")

    conn.commit()

    # Verify key fixes
    print(f"\nPatched {patched} countries.")
    print("\n--- Verification of critical fixes ---")
    
    verify_codes = ['CF', 'TW', 'SK', 'RE', 'YT', 'AI', 'GP', 'MQ', 'JE', 'SH', 'EH', 'NR']
    cursor.execute(f"""
        SELECT country_code, name, median_age, life_expectancy_male, life_expectancy_female, urban_population_pct, birth_rate, death_rate
        FROM country_demographics 
        WHERE country_code IN ({','.join('?' * len(verify_codes))})
        ORDER BY country_code
    """, verify_codes)
    
    print(f"{'CC':<4} {'Name':<35} {'MedAge':>7} {'LifeM':>6} {'LifeF':>6} {'Urban':>6} {'Birth':>6} {'Death':>6}")
    print("-" * 90)
    for row in cursor.fetchall():
        print(f"{row[0]:<4} {row[1]:<35} {row[2]:>7.1f} {row[3]:>6.1f} {row[4]:>6.1f} {row[5]:>6.1f} {row[6]:>6.1f} {row[7]:>6.1f}")

    # Re-run fallback detection
    print("\n--- Fallback cluster check (should be reduced) ---")
    for col, label in [("life_expectancy_male", "LifeM"), ("life_expectancy_female", "LifeF"), ("urban_population_pct", "Urban%")]:
        cursor.execute(f"SELECT {col}, COUNT(*) as cnt FROM country_demographics GROUP BY {col} HAVING cnt >= 5 ORDER BY cnt DESC LIMIT 5")
        clusters = cursor.fetchall()
        if clusters:
            print(f"\n{label} - most common values:")
            for val, cnt in clusters:
                print(f"  {val}: {cnt} countries")

    # Check for any remaining LifeM < 45
    cursor.execute("SELECT country_code, name, life_expectancy_male FROM country_demographics WHERE life_expectancy_male < 45")
    bad = cursor.fetchall()
    if bad:
        print(f"\nREMAINING: LifeM < 45:")
        for r in bad: print(f"  {r[0]} {r[1]}: {r[2]}")
    else:
        print("\nNo remaining LifeM < 45 issues!")

    conn.close()
    print("\nDone!")

if __name__ == "__main__":
    main()
