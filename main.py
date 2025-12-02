import sqlite3

DB = "books.db"

def connect():
    conn = sqlite3.connect(DB)
    cursor = conn.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS books(
                        id INTEGER PRIMARY KEY AUTOINCREMENT,
                        title TEXT,
                        author TEXT,
                        genre TEXT,
                        status TEXT
                    )''')
    conn.commit()
    return conn

def add_book():
    title = input("Título: ")
    author = input("Autor: ")
    genre = input("Género: ")
    status = input("Estado (leído/no leído): ")
    conn = connect()
    conn.execute("INSERT INTO books(title,author,genre,status) VALUES(?,?,?,?)",
                 (title, author, genre, status))
    conn.commit()
    conn.close()
    print("Libro agregado.")

def update_book():
    book_id = input("ID del libro a actualizar: ")
    title = input("Nuevo título: ")
    author = input("Nuevo autor: ")
    genre = input("Nuevo género: ")
    status = input("Nuevo estado (leído/no leído): ")
    conn = connect()
    conn.execute("UPDATE books SET title=?, author=?, genre=?, status=? WHERE id=?",
                 (title, author, genre, status, book_id))
    conn.commit()
    conn.close()
    print("Libro actualizado.")

def delete_book():
    book_id = input("ID del libro a eliminar: ")
    conn = connect()
    conn.execute("DELETE FROM books WHERE id=?", (book_id,))
    conn.commit()
    conn.close()
    print("Libro eliminado.")

def list_books():
    conn = connect()
    result = conn.execute("SELECT * FROM books").fetchall()
    conn.close()
    for r in result:
        print(r)

def search_books():
    field = input("Buscar por (titulo/autor/genero): ").lower()
    term = input("Ingrese el término de búsqueda: ")
    if field not in ["titulo","autor","genero"]:
        print("Campo inválido.")
        return
    field_map = {"titulo":"title","autor":"author","genero":"genre"}
    conn = connect()
    result = conn.execute(f"SELECT * FROM books WHERE {field_map[field]} LIKE ?", (f"%{term}%",)).fetchall()
    conn.close()
    for r in result:
        print(r)

def menu():
    while True:
        print("\n--- Menú ---")
        print("1. Agregar libro")
        print("2. Actualizar libro")
        print("3. Eliminar libro")
        print("4. Ver libros")
        print("5. Buscar libros")
        print("6. Salir")
        op = input("Elija opción: ")
        if op == "1":
            add_book()
        elif op == "2":
            update_book()
        elif op == "3":
            delete_book()
        elif op == "4":
            list_books()
        elif op == "5":
            search_books()
        elif op == "6":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")

if __name__ == "__main__":
    menu()
