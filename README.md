# Security Log Analyzer

A Python-based cybersecurity tool that analyzes SSH authentication logs to detect possible brute-force login attacks.

The tool scans log files for repeated failed login attempts from the same IP address and flags suspicious activity that may indicate an attacker attempting to gain unauthorized access.

---

## Features

- Detects repeated failed login attempts
- Identifies suspicious IP addresses
- Flags possible brute-force attacks
- Command-line interface (CLI)
- Configurable detection threshold

---

## Technologies Used

- Python
- Regular Expressions (regex)
- argparse (CLI arguments)
- Log parsing

---

## Project Structure

```
security-log-analyzer
│
├── analyzer.py
├── sample_log.txt
└── README.md
```

---

## Example Log Format

Example SSH authentication log entry:

```
Mar 15 10:01:12 server sshd[1234]: Failed password for root from 192.168.1.10 port 22 ssh2
```

---

## Installation

Clone the repository:

```
git clone https://github.com/YOURUSERNAME/security-log-analyzer.git
```

Navigate to the project folder:

```
cd security-log-analyzer
```

---

## Usage

Run the analyzer with a log file:

```
python analyzer.py sample_log.txt
```

Example with a custom detection threshold:

```
python analyzer.py sample_log.txt --threshold 3
```

---

## Example Output

```
Security Log Analysis

Possible brute force attacks detected:

IP Address: 192.168.1.10
Failed Attempts: 5
```

---

## Security Concept

Brute-force attacks occur when an attacker repeatedly attempts to guess passwords by trying many login combinations. Monitoring repeated failed login attempts from the same IP address helps identify potential attackers and is a common detection method used by security operations centers (SOC).

---

## Future Improvements

- Real-time log monitoring
- Geolocation analysis of attacker IPs
- Visualization dashboard
- Support for additional log formats

---

## Author

Kaysen Acfalle
