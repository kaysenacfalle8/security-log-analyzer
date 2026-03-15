import re
from collections import defaultdict
import argparse


def load_logs(file_path):
    with open(file_path, "r") as f:
        logs = f.readlines()
    return logs


def detect_failed_logins(logs):

    failed_attempts = defaultdict(int)

    for line in logs:

        if "Failed password" in line:

            ip_match = re.search(r'\d+\.\d+\.\d+\.\d+', line)

            if ip_match:
                ip = ip_match.group()
                failed_attempts[ip] += 1

    return failed_attempts


def detect_bruteforce(failed_attempts, threshold=5):

    alerts = {}

    for ip, count in failed_attempts.items():

        if count >= threshold:
            alerts[ip] = count

    return alerts


def main():

    parser = argparse.ArgumentParser(description="Security Log Analyzer")
    parser.add_argument("logfile", help="Path to log file")
    args = parser.parse_args()

    logs = load_logs(args.logfile)

    failed_attempts = detect_failed_logins(logs)

    alerts = detect_bruteforce(failed_attempts)

    print("\nSecurity Log Analysis\n")

    if alerts:
        print("Possible brute force attacks detected:\n")

        for ip, attempts in alerts.items():
            print(f"IP Address: {ip}")
            print(f"Failed Attempts: {attempts}\n")

    else:
        print("No suspicious activity detected.")


if __name__ == "__main__":
    main()