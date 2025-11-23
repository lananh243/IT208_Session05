import csv, os
# Thao tac doc file csv
with open("Session05_File/product.csv", mode="r", encoding="utf-8") as product_files:
    products = csv.reader(product_files)
    for product in products:
        print(product)

    
# Thao tac ghi file
with open("Session05_File/user.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["Id", "Name", "Age", "Email"])
    writer.writerow([1, "Nguyen Van A", 20, "a@gmail.com"])
    writer.writerow([2, "Nguyen Van B", 13, "b@gmail.com"])
    writer.writerow([3, "Nguyen Van C", 40, "c@gmail.com"])
    writer.writerow([4, "Nguyen Van D", 23, "d@gmail.com"])

# Lay ra thu muc hien tai
print(f"Duong dan hien tai: {os.getcwd()}")

# Thay doi thu muc lam viec
