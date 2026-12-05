path = "week01-python-revision/Day_03/9_Server_Log_Analyzer/server.log"

def read_log(path):
    try:
        with open(path, 'r') as f:
            return [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: The file '{path}' was not found.")
        return []

def parse_line(line):
    try:
        return line.strip().split(" ", 3)
    except Exception as e:
        print(f"Error parsing line: {e}")
        return []

def analyze(lines):
    counts = {"INFO": 0, "WARNING": 0, "ERROR": 0}
    errors = []
    for line in lines:
        parts = parse_line(line)
        if len(parts) <4:
            print(f"Malformed line: {line}")
            continue
        date, time, log_level, message = parts
        timestamp = f"{date} {time}"
        
        if log_level in counts:
            counts[log_level] += 1
            if log_level == "ERROR":
                errors.append((timestamp, message))
        else:
            print(f"Unknown log level '{log_level}' in line: {line}")
    return counts, errors

def main():
    lines = read_log(path=path)
    if not lines:
        print("No log entries to analyze.")
        return
    counts, errors = analyze(lines)
    print("Log Level Counts:")
    for level, count in counts.items():
        print(f"{level}: {count}")  
    print("Errors:")
    for timestamp, message in errors[-3:]:
        print(f"{timestamp} ERROR {message}")

if __name__ == "__main__":
    main()