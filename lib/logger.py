from datetime import datetime
import os

LOG_PATH = "data/user_logs.txt"

def log_action(action, log_file=LOG_PATH):
    """Append a user action with a timestamp to the log file."""
    dt = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(log_file, "a") as file:
        file.write(f"[{dt}] {action}\n")
        
        
    

def search_logs(keyword, log_file=LOG_PATH):
    """Search the log file for lines that match a keyword."""
    try:
        with open(log_file, "r") as file:
            for line in file:
                if keyword in line:
                    print(line.strio())
    except FileNotFoundError:
        print("File not found!")
    


# log_action("User logged in")
# log_action("User logged out")
# log_action("User logged in two times")
# log_action("User logged in three times")

search_logs("user")