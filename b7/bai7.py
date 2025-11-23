from pathlib import Path

# Thư mục hiện tại
current_dir = Path("Session05_File")

print("Danh sách file .txt trong thư mục hiện tại:")

for file in current_dir.iterdir():
    if file.is_file() and file.suffix == ".txt":
        print(file.name)
