with open("Session05_File/b1/file.tsx", "r", encoding="utf-8") as file:
    content = file.read()

print("Nội dung hiện tại trong file:")
print(content)


new_line = input("Nhập dòng văn bản muốn thêm: ")
with open("Session05_File/b1/file.tsx", "a", encoding="utf-8") as file:
    file.write("\n" + new_line)

print("Đã ghi nội dung mới vào file!")