import sqlite3

def init_db():
    conn = sqlite3.connect("todos.db")
    conn.execute("CREATE TABLE IF NOT EXISTS todo (id INTEGER PRIMARY KEY, task TEXT)")
    conn.commit()
    conn.close()

def main():
    init_db()
    print("Todo database initialized successfully. DB stored in todos.db.")

if __name__ == "__main__":
    main()
