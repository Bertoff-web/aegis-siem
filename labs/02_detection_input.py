
# AegisSIEM - Interactive Detection Lab

threshold = 5

try:
    failed_attempts = int(input("Failed attempts: "))

    if failed_attempts < 0:
        print("[ERROR] Negative value is not allowed")

    elif failed_attempts >= threshold:
        print("[ALERT] Possible brute force")

    else:
        print("[INFO] No alert triggered")

except ValueError:
    print("[ERROR] Enter a valid integer")

