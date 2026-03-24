import mysql.connector
import random
from datetime import datetime

def connect_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Pradeep@44",
        database="threatintel"
    )

# Keep some attackers repeating
known_attackers = [
    "185.23.45.12",
    "91.200.12.55",
    "103.45.67.89"
]

def generate_ip():
    # 70% chance reuse attacker, 30% new IP
    if random.random() < 0.7:
        return random.choice(known_attackers)
    return ".".join(str(random.randint(1, 255)) for _ in range(4))

def generate_log(ip):
    actions = [
        f"Login from {ip}",
        f"Attack detected from IP: {ip}",
        f"Suspicious connection from {ip}",
        f"High traffic detected from {ip}",
        f"Malicious access from {ip}"
    ]
    return random.choice(actions)

def run_collector():
    db = connect_db()
    cursor = db.cursor()

    print("Generating realistic attack patterns...")

    for _ in range(10):  # more data
        ip = generate_ip()
        log_line = generate_log(ip)

        # Insert into DB
        cursor.execute(
    "INSERT IGNORE INTO threats (indicator, type, source) VALUES (%s, %s, %s)",
    (ip, "IP", "Pattern Generator")
)

        # Write to log file
        with open("server_logs.txt", "a") as f:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{timestamp} - {log_line}\n")

        print(f"Generated: {ip}")

    db.commit()
    db.close()

    print("✅ Realistic traffic generated!")


if __name__ == "__main__":
    run_collector()