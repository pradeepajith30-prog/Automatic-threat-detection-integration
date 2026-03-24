import mysql.connector
import time

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Pradeep@44",
        database="threatintel"
    )

def run_cleanup():
    print("🧹 Smart cleanup started (keeping last 10 alerts)...")

    while True:
        try:
            db = connect_db()
            cursor = db.cursor()

            cursor.execute("""
                DELETE FROM alerts
                WHERE id NOT IN (
                    SELECT id FROM (
                        SELECT id FROM alerts
                        ORDER BY timestamp DESC
                        LIMIT 10
                    ) AS temp
                )
            """)

            deleted = cursor.rowcount
            db.commit()
            db.close()

            print(f"🧹 Removed {deleted} old alerts (kept latest 10)")

        except Exception as e:
            print(f"❌ Cleanup error: {e}")

        time.sleep(10)  # run every 10 sec


if __name__ == "__main__":
    run_cleanup()