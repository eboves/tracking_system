from db import connect


# ADD NEW SNEAKER TO DATABASE
def add_sneaker():
    brand = input("Insert sneaker brand: ").strip()
    model = input("Insert sneaker model: ").strip()

    with connect() as conn:
        conn.execute(
            """INSERT INTO Sneakers
                (brand, model) VALUES (?, ?)
        """, (brand, model))
    print("Adding sneaker...")

# EDIT SNEAKERS
def edit_sneaker():
    view_sneaker()
    sneaker_id = input("Enter sneaker's id: ").strip()
    brand = input("New brand: ").strip()
    model = input("New model: ").strip()
    
    with connect() as conn:
        cur = conn.execute("UPDATE Sneakers SET brand = ?, model = ? WHERE id = ?", (brand, model, sneaker_id))

    if cur.rowcount == 0:
        print("No sneaker with that ID.")
    else:
        print("Sneaker edited")

# DELETE SNEAKER BASED ON ID
def delete_sneaker():
    view_sneaker()
    sneaker_id = input("Enter sneaker id to be deleted: ").strip()

    with connect() as conn:
        cur = conn.execute("DELETE FROM Sneakers WHERE id = (?)", (sneaker_id,))
    if cur.rowcount == 0:
        print("No Sneaker with that ID.")
    else:
        print("Sneaker Deleted.")

# DISPLAY ALL SNEAKERS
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