import sqlite3

conn = sqlite3.connect("edge_data.db")
cursor = conn.cursor()

print("Last 10 stored records")
print("-" * 70)

rows = cursor.execute("""
SELECT id, timestamp, device, temperature, event
FROM readings
ORDER BY id DESC
LIMIT 10
""")

for row in rows:
    print(row)

print("\nHIGH events only")
print("-" * 70)

high_rows = cursor.execute("""
SELECT id, timestamp, device, temperature, event
FROM readings
WHERE event = ?
ORDER BY id DESC
""", ("HIGH",))

for row in high_rows:
    print(row)

conn.close()
