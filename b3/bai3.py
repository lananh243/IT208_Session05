import json

with open("Session05_File/b3/user_data.json",mode="r",encoding="utf-8") as file:
    data = json.load(file)
    print(f"Danh sach nguoi dung: {data}")

    for user in data:
        if user['id'] == 3:
            print(f"Name = {user['name']}, Age = {user['age']}")
            break


new_user = {
    "id": 5,
    "name": "Lan",
    "age": 20
}
data.append(new_user)

with open("Session05_File/b3/user_data.json",mode="w",encoding="utf-8") as file:
    json.dump(data, file, indent=4)

print("Đã thêm người dùng mới và ghi lại vào file JSON!")