import re

log_file = "logs/apache.log"

failed_logins = 0
forbidden_requests = 0

with open(log_file, "r") as file:
    for line in file:
        if "401" in line:
            failed_logins += 1
        elif "403" in line:
            forbidden_requests += 1

print("===== Log File Analysis Report =====")
print("Failed Login Attempts (401):", failed_logins)
print("Forbidden Requests (403):", forbidden_requests)