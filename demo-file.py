# Cac thao tac lam viec voi file (read, write, exit)
# Thao tac doc file
file_path = "Session05_File/document.txt"

file = open(file_path, "r", encoding="utf-8")
content = file.read()

print(f"{content}")

# Ket thuc doc file
file.close()

# Cach 1
# Thao tac ghi file
# create_file = open("README.md", "w", encoding="utf-8")
# create_file.write("# Tieu de 1\n")
# create_file.write("## Tieu de 2\n")
# create_file.write("### Tieu de 3\n")

# # Dong file
# create_file.close

# Cach 2
try:
    with open("Session05_File/README.md", "w",
              encoding="utf-8") as create_file:
        create_file.write("# Tieu de 1\n")
        create_file.write("## Tieu de 2\n")
        create_file.write("### Tieu de 3\n")
except FileNotFoundError:
    print("Khong tim thay file")
except IOError:
    print("Da co loi trong qua trinh doc/ghi file")


image_file = open("Session05_File/images/avatar.png", "w", encoding="utf-8")