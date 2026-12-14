from db import connect



def add_sneaker():
    brand = input("Insert sneaker brand: ").strip()
    model = input("Insert sneaker model: ").strip()

    with connect() as conn:
        conn.execute(
            """INSERT INTO Sneakers
                (brand, model) VALUES (?, ?)
        """, (brand, model))
    print("Adding sneaker...")

def edit_sneaker():
    print("Editing sneaker...")

def delete_sneaker():
    view_sneaker()
    sneaker_id = input("Enter sneaker id to be deleted: ").strip()

    with connect() as conn:
        cur = conn.execute("DELETE FROM Sneakers WHERE id = (?)", (sneaker_id,))
    if cur.rowcount == 0:
        print("No Sneaker with that ID.")
    else:
        print("Sneaker Deleted.")

def view_sneaker():
    with connect() as conn:
        cur = conn.execute("""
            SELECT id, brand, model FROM Sneakers
""")
        result = cur.fetchall()
    if not result:
        print("No sneakers yet...")
    for sneaker_id, brand, model in result:
        print(f"{sneaker_id} - {brand}: {model}")
    # print(result)