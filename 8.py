import sqlite3

connection = sqlite3.connect('books.sl3')

cursor = connection.cursor()

sql = """
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        price REAL NOT NULL DEFAULT 0.0
    );"""

cursor.execute(sql)

sql = 'select * from books b where b.price > 20'
cursor.execute(sql)
books = cursor.fetchall()
for book in books:
    id,name,price = book
    print(f"{id} | {name} | {price*60}₴  (+{price*0.2 + price*60}₴")




with open("books.txt", "r", encoding="utf-8") as books_file:
    for book_line in books_file:
        line = book_line.strip().split("|")
        name = line[0]
        price = float(line[1])

        sql = "INSERT INTO books (name, price) VALUES (?, ?);"
        cursor.execute(sql, (name, price))

connection.commit()

connection.close()
