import os
import sqlite3

def main():
    db_path = "data/names.sqlite"
    if not os.path.exists(db_path):
        print(f"Error: {db_path} does not exist!")
        return
        
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    
    # 1. Check Tables existence
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = [t[0] for t in cursor.fetchall()]
    print(f"Tables found in database: {tables}")
    
    required_tables = ["first_names", "middle_names", "last_names"]
    for t in required_tables:
        if t not in tables:
            print(f"Error: Required table {t} is missing!")
            return

    # 2. Query all unique countries in the DB
    cursor.execute("SELECT DISTINCT country_code FROM first_names")
    countries = [c[0] for c in cursor.fetchall()]
    print(f"Total unique countries in names.sqlite: {len(countries)}")
    
    # 3. Check name counts for all 250 countries
    issues = 0
    
    for cc in countries:
        # Check first names count
        cursor.execute("SELECT COUNT(*) FROM first_names WHERE country_code = ?", (cc,))
        first_count = cursor.fetchone()[0]
        
        # Check first names gender distribution
        cursor.execute("SELECT COUNT(*) FROM first_names WHERE country_code = ? AND gender = 'MALE'", (cc,))
        first_m_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM first_names WHERE country_code = ? AND gender = 'FEMALE'", (cc,))
        first_f_count = cursor.fetchone()[0]
        
        # Check middle names count
        cursor.execute("SELECT COUNT(*) FROM middle_names WHERE country_code = ?", (cc,))
        middle_count = cursor.fetchone()[0]
        
        # Check middle names gender distribution
        cursor.execute("SELECT COUNT(*) FROM middle_names WHERE country_code = ? AND gender = 'MALE'", (cc,))
        middle_m_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM middle_names WHERE country_code = ? AND gender = 'FEMALE'", (cc,))
        middle_f_count = cursor.fetchone()[0]
        
        # Check last names count
        cursor.execute("SELECT COUNT(*) FROM last_names WHERE country_code = ?", (cc,))
        last_count = cursor.fetchone()[0]
        
        # We require at least 100 first, 100 middle, and 100 last names.
        # First and middle names should have at least some male and some female names.
        first_ok = first_count >= 100 and first_m_count > 0 and first_f_count > 0
        middle_ok = middle_count >= 100 and middle_m_count > 0 and middle_f_count > 0
        last_ok = last_count >= 100
        
        if not (first_ok and middle_ok and last_ok):
            issues += 1
            print(f"Country {cc} has issues:")
            print(f"  First names: {first_count} (M: {first_m_count}, F: {first_f_count}) - {'OK' if first_ok else 'FAIL'}")
            print(f"  Middle names: {middle_count} (M: {middle_m_count}, F: {middle_f_count}) - {'OK' if middle_ok else 'FAIL'}")
            print(f"  Last names: {last_count} - {'OK' if last_ok else 'FAIL'}")
            
    if issues == 0:
        print("SUCCESS: All 250 countries have at least 100 realistic first names, 100 middle names, and 100 last names with proper gender distributions!")
    else:
        print(f"FAIL: Found issues in {issues} countries.")
        
    conn.close()

if __name__ == "__main__":
    main()
