with open("Session05_File/document.txt", "r", encoding="utf-8") as file:
    content = file.read()

# Tách từ theo khoảng trắng
words = content.split()

# Đếm số từ
word_count = len(words)

print(f"Số từ trong file là: {word_count}")
