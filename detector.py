import mysql.connector
import time
import os

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Pradeep@44",
        database="threatintel"
    )

def run_detector():
    print("🚀 [SYSTEM START] Professional Threat Detector is Active...")

    processed_lines = set()

    while True:
        try:
            db = connect_db()
            cursor = db.cursor()

            # Get bad IPs
            cursor.execute("SELECT indicator FROM threats")
            bad_ips = [row[0] for row in cursor.fetchall()]

            if os.path.exists("server_logs.txt"):
                with open("server_logs.txt", "r") as file:
                    for line in file:
                        line = line.strip()

                        if line not in processed_lines:
                            for ip in bad_ips:
                                if ip in line:
                                    print(f"🚨 [ALERT] Threat Detected: {ip}")

                                    # 🔥 Prevent duplicates
                                    check_sql = """
                                    SELECT id FROM alerts 
                                    WHERE matched_indicator = %s AND log_line = %s
                                    """
                                    cursor.execute(check_sql, (ip, line))
                                    result = cursor.fetchone()

                                    if not result:
                                        insert_sql = """
                                        INSERT INTO alerts (matched_indicator, log_line)
                                        VALUES (%s, %s)
                                        """
                                        cursor.execute(insert_sql, (ip, line))
                                        db.commit()

                            processed_lines.add(line)

            cursor.close()
            db.close()

        except Exception as e:
            print(f"❌ [ERROR] {e}")

        time.sleep(5)

if __name__ == "__main__":
    run_detector()