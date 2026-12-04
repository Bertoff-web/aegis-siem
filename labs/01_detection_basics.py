 
# AegisSIEM - Detection Basics
# Educational security simulation

username = "admin"
source_ip = "192.0.2.50"
failed_attempts = 5
threshold = 5

print("=== AegisSIEM Detection Lab ===")
print(f"User: {username}")
print(f"Source IP: {source_ip}")
print(f"Failed attempts: {failed_attempts}")

if failed_attempts >= threshold:
    print("[ALERT] Possible brute force")
else:
    print("[INFO] No alert triggered")
