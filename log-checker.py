from collections import Counter
import re
import sys
from pathlib import Path

log_file = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("auth.log")
threshold = 5
failed_by_ip = Counter()

try:
    if log_file.stat().st_size == 0:
        print(f"Error: log file is empty: {log_file}")
        sys.exit(1)

    with log_file.open("r", encoding="utf-8") as file:
        for line in file:
            if "Failed password" not in line:
                continue

            match = re.search(r"\bfrom\s+(\d{1,3}(?:\.\d{1,3}){3})\b", line)
            if match:
                failed_by_ip[match.group(1)] += 1

    if not failed_by_ip:
        print("No failed-login entries with IP addresses found.")
    else:
            
            
        flagged = {
            ip: count
            for ip, count in failed_by_ip.items()
            if count >= threshold
        }

        for ip, count in sorted(failed_by_ip.items()):
            status = " — FLAGGED" if ip in flagged else ""
            print(f"{ip}: {count} failed logins{status}")

        print(f"\nFlagged IPs (threshold: {threshold}):")
        if flagged:
            for ip, count in sorted(flagged.items()):
                print(f"{ip}: {count} failed logins")
        else:
            print("None")


except FileNotFoundError:
    print(f"Error: log file not found: {log_file}")
except OSError as error:
    print(f"Could not read the log file: {error}")
