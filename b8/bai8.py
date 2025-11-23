from datetime import datetime

today = datetime.today().date()

with open("Session05_File/b8/log.txt", "r", encoding="utf-8") as file:
    for line in file:
        timestamp_str, message = line.split(" - ", 1)
        timestamp = datetime.strptime(timestamp_str, "%Y-%m-%d %H:%M:%S")
            
        # Kiểm tra nếu ngày của timestamp là hôm nay
        if timestamp.date() == today:
            print(line)