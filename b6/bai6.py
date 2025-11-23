import json

with open("Session05_File/b6/inventory.json", mode="r", encoding="utf-8") as file:
    data = json.load(file)
    print(f"Danh sach san pham: {data}")

new_data = {
    "id": 5,
    "name": "Hong Xiem",
    "quantity": 13,
    "price": 180
}
data.append(new_data)

with open("Session05_File/b6/inventory.json",mode="w",encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("Đã thêm san pham mới và ghi lại vào file JSON!")