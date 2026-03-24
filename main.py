import time
import os

while True:
    print("Fetching threat feeds...")
    os.system("python collector.py")

    print("Running detection...")
    os.system("python detector.py")

    print("Cycle complete. Waiting 5 minutes...\n")

    time.sleep(300)  # 5 minutes