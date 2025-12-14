from pathlib import Path
import csv
import json


csv_path = Path("student_data_manager/students.csv")

students = []
math_total = 0
biology_total = 0
chemistry_total = 0
count = 0

with csv_path.open("r") as f:
    reader = csv.DictReader(f)
    for row in reader:
        student = {
            "id": int(row["id"]),
            "name": row["name"],
            "math": float(row["math"]),
            "biology": float(row["biology"]),
            "chemistry": float(row["chemistry"]),
        }

        student["average"] = round((student["math"] + student["biology"] + student["chemistry"]) / 3, 2)
        students.append(student)
        

        math_total += float(row["math"])
        biology_total += float(row["biology"])
        chemistry_total += float(row["chemistry"])
        count += 1

subject_averages = {
    "math_average": round(math_total / count, 2),
    "biology_average": round(biology_total / count, 2),
    "chemistry_average": round(chemistry_total / count, 2)
}

top_student = max(students, key=lambda s: s["average"])


json_path = Path("student_data_manager/results.json")

with json_path.open("w") as f:
    json_path.write_text(json.dumps(subject_averages, indent=4))


txt_path = Path("student_data_manager/summary.txt")

summary_text = (
    "Top Student Summary\n"
    "-------------------\n"
    f"ID: {top_student['id']}\n"
    f"Name: {top_student['name']}\n"
    f"Math: {top_student['math']}\n"
    f"Biology: {top_student['biology']}\n"
    f"Chemistry: {top_student['chemistry']}\n"
    f"Average: {top_student['average']}\n"
)

with txt_path.open("w") as f:
    f.write(summary_text)