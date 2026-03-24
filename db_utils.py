import mysql.connector

def delete_fake_data():
    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Pradeep@44",
        database="threatintel"
    )

    cursor = db.cursor()

    cursor.execute("DELETE FROM alerts WHERE id = 3")

    db.commit()
    print("Fake data removed")