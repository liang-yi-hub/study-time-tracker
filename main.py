import csv

totals = {}

with open("study_log.csv", encoding="utf-8-sig", newline="") as file:
    for row in csv.DictReader(file):
        course = row["课程"]
        minutes = int(row["分钟"])
        totals[course] = totals.get(course, 0) + minutes

for course, minutes in totals.items():
    print(f"{course}：{minutes} 分钟")
