import csv

high_students = []
with open("Session05_File/b2/students.csv", mode="r", encoding="utf-8") as students_csv:
    students = csv.DictReader(students_csv)  
    
    print("Danh sách học sinh có grade >= 7:")
    for student in students:
        if float(student['grade']) >= 7:
            print(student)

            # lưu vào list để ghi ra file
            high_students.append([student['name'], student['age'], student['grade']])

with open("Session05_File/b2/high_grade_students.csv", mode="w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    # Ghi header
    writer.writerow(["name", "age", "grade"])

    # Ghi dữ liệu
    writer.writerows(high_students)

print("Đã ghi nội dung vào file moi!")