import os

file_exists = os.path.exists("Session05_File/document.txt")

if file_exists:
    print("File đã tồn tại.")
else:
    print("File không tồn tại.")