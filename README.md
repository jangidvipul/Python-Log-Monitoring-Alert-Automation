# Python Log Monitoring & Alert Automation

## 📌 Project Overview
This project demonstrates how Python can be used to automate log monitoring and alerting tasks.  
The script analyzes application log files, detects different log levels such as **ERROR**, **WARNING**, and **INFO**, generates a summarized report, and raises alerts when error counts exceed a defined threshold.

The main goal of this project is to reduce manual log inspection, improve visibility into application health, and simulate real-world monitoring automation used by **Platform Engineering and DevOps teams**.

---

## 🗂️ Folder Structure


log-monitoring-project/
├── log_monitor.py        # Main Python automation script
├── app.log               # Sample application log file (input)
├── log_report.txt        # Auto-generated log analysis report (output)
└── README.md             # Project documentation

---

## ⚙️ How the Project Works

1. The user provides the log file name as a command-line argument.
2. The Python script opens the log file safely using proper file handling.
3. Each log line is read one by one to avoid memory issues.
4. Log levels (**ERROR**, **WARNING**, **INFO**) are detected using string matching.
5. Counts are stored using Python dictionaries.
6. A timestamped report is generated automatically.
7. If the number of **ERROR** logs crosses a defined threshold, an alert is raised.

---

## 🤖 How This Project Helps in Automation

### Manual Process (Without Automation)
- An engineer manually opens log files
- Reads each line
- Counts errors and warnings
- Writes summaries by hand

This process is slow, repetitive, and error-prone.

---

### Automated Process (With This Project)
- The Python script automatically reads the log file
- Detects issues and log levels
- Generates a report
- Raises alerts when needed

### Benefits
- Saves time
- Reduces human error
- Repeatable and reliable
- Suitable for large log files

---

## 🚀 How to Run the Project

### Prerequisites
- Python 3 installed

### Steps
```bash
cd log-monitoring-project
python log_monitor.py app.log
