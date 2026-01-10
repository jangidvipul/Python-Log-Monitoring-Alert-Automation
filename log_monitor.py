import sys
from datetime import datetime

# Threshold for alerting
ERROR_THRESHOLD = 1

# Analyze I/P sample log file and returns 'counts' for Summary file
def analyze_logs(filename):
   
   # Dictionary for counting errors and warnings!!
    counts = {
        "ERROR": 0,
        "WARNING": 0,
        "INFO": 0
    }

   # Exception Handling to prevent script from crash⚠️
    try:
        with open(filename, "r") as file:
            for line in file:
                if "ERROR" in line:
                    counts["ERROR"] += 1
                elif "WARNING" in line:
                    counts["WARNING"] += 1
                elif "INFO" in line:
                    counts["INFO"] += 1

    except FileNotFoundError:
        print("❌ Log file not found:", filename)
        return None

    return counts

# To auto generate O/P Summary file as 'log_report.txt'
def generate_report(filename, counts):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    report_name = "log_report.txt"

   # Open report_name as "write" Mode for writting Summary report inside it
    with open(report_name, "w") as report:
        report.write("Log Monitoring Report\n")
        report.write(f"Generated at: {timestamp}\n")
        report.write(f"Source file: {filename}\n\n")

        for level, count in counts.items():
            report.write(f"{level}: {count}\n")

        if counts["ERROR"] > ERROR_THRESHOLD:
            report.write("\nALERT: High number of ERROR logs detected!\n")

    return report_name


if __name__ == "__main__":

    if len(sys.argv) < 2:
        print("Usage: python log_monitor.py <logfile>")
        sys.exit(1)

    # Take the I/P sample log file from CLI
    log_file = sys.argv[1] 

   # return 'counts' Dictionary into our "result" var.
    result = analyze_logs(log_file) 

    if result:
       
       # First get auto generated final O/P summary file into 'report_file'
        report_file = generate_report(log_file, result)

        print("✅ Log analysis completed")
        print("\nSummary:-\n")
        
        # Traversing 'counts' Dictionary items-List[]
        for level, count in result.items():
            print(f"{level}: {count}")

        print(f"\n📄 Report saved to: {report_file}")

        if result["ERROR"] > ERROR_THRESHOLD:
            print("🚨 ALERT: Error threshold exceeded!!\n")
