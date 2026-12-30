"""SQLite ETL Loader - original, stdlib only."""
import sqlite3
def load_rows(db, rows):
 c=sqlite3.connect(db);c.execute('CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY,name TEXT)');c.executemany('INSERT OR REPLACE INTO items VALUES(?,?)',rows);c.commit();n=c.execute('SELECT COUNT(*) FROM items').fetchone()[0];c.close();return n

if __name__=="__main__":
    print("SQLite ETL Loader ready")
