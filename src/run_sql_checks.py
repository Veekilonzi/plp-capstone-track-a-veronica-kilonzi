
import sqlite3
import re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
SQL_FILE = ROOT / "sql" / "queries.sql"
DB_FILE = ROOT / "data" / "processed" / "duka_electronics.db"

sql_text = SQL_FILE.read_text(encoding="utf-8")
sections = re.split(r"(?=-- QUERY \d+:)", sql_text)

with sqlite3.connect(DB_FILE) as conn:
    passed = 0

    for section in sections:
        if not section.strip().startswith("-- QUERY"):
            continue

        title = section.splitlines()[0]
        query = "\n".join(
            line for line in section.splitlines()
            if not line.strip().startswith("--")
        ).strip()

        if not query:
            continue

        try:
            result = pd.read_sql_query(query, conn)
            print(f"\n{title}")
            print(result.head(5).to_string(index=False))
            print("STATUS: PASSED")
            passed += 1
        except Exception as error:
            print(f"\n{title}")
            print(f"STATUS: FAILED - {error}")

print(f"\nSQL CHECK COMPLETE: {passed}/8 queries passed.")
