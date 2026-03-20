import sqlite3

conn = sqlite3.connect('library.db')
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    year INTEGER,
    is_available BOOLEAN
)
''')

books_data = [
    ('Мастер и Маргарита', 'Михаил Булгаков', 1967, True),
    ('1984', 'Джордж Оруэлл', 1949, True),
    ('Преступление и наказание', 'Федор Достоевский', 1866, False)
]
cursor.executemany('INSERT INTO books (title, author, year, is_available) VALUES (?, ?, ?, ?)', books_data)

print("Все книги:")
cursor.execute('SELECT * FROM books')
for book in cursor.fetchall():
    print(book)

cursor.execute('UPDATE books SET is_available = ? WHERE id = ?', (True, 3))

cursor.execute('DELETE FROM books WHERE id = ?', (2,))

conn.commit()

print("\nИтоговый список книг:")
cursor.execute('SELECT * FROM books')
for book in cursor.fetchall():
    print(book)

conn.close()
