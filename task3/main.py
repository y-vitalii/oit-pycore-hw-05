import sys


def main():
    if len(sys.argv) == 3:
        _, path, level = sys.argv
    elif len(sys.argv) == 2:
        _, path = sys.argv
        level = None
    else:
        return 'Path not provided'
    
    logs = load_logs(path)
    if not logs:
        return

    logs_count = count_logs_by_level(logs)
    display_log_counts(logs_count)
    
    if not level:
        return
    
    logs_by_level = filter_logs_by_level(logs, level)
    if logs_by_level:
        print(f"Деталі логів для рівня '{level.upper()}':")
        for log in logs_by_level:
            print(f'{log["date"]} - {log["message"]}')
    

def parse_log_line(line: str) -> dict:
    """
    Parse a single log line into a dict.
    """
    try:
        date, time, type, message = line.strip().split(' ', 3)
    
        return {
            "date": f"{date} {time}",
            "type": type,
            "message": message
        }
    except Exception as e:
        print(f'Parse a log error {e}')
        return None

def load_logs(file_path: str) -> list:
    """
    Load logs from a file and convert each line into a dictionary.
    """
    try:
        logs_dict = []
        with open(file_path, 'r', encoding='utf-8') as file:
            logs = file.readlines()
            
        for log_line in logs:
            log = parse_log_line(log_line)
            logs_dict.append(log)

        return logs_dict    
        
    except FileNotFoundError:
        print('File not found')
        return []
    except Exception as e:
        print(f'Exception {e}')
        return []
    
def filter_logs_by_level(logs: list, level: str) -> list:
    """
    Filter logs by logging level.
    """
    return list(filter(lambda log: log and log["type"].upper() == level.upper(), logs))

def count_logs_by_level(logs: list) -> dict:
    """
    Count how many logs for each log level exist.
    """
    logs_count = {}
    for log in logs:
        if log:
            log_type = log.get("type")
            logs_count[log_type] = logs_count.get(log_type, 0) + 1
    
    return logs_count

def display_log_counts(counts: dict):
    """
    Print summary of logs count by level.
    """
    print("Рівень логування | Кількість")
    for key in counts:
        print(f"{key} | {counts[key]}")
    

if __name__ == "__main__":
    main()