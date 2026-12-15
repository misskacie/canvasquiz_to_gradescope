import requests
from dotenv import dotenv_values
import csv
import time

ENV = dotenv_values(".env")
CANVASCOOKIESTR=ENV["CANVAS_SESSION_COOKIES"]
CANVAS_COURSE_ID=000000
CANVAS_QUIZ_ID=0000000
assignment_prefix = f"https://canvas.lms.unimelb.edu.au/courses/{CANVAS_COURSE_ID}/quizzes/{CANVAS_QUIZ_ID}/"
specific_path = assignment_prefix + "history?user_id={USER_ID}&version=1&headless=1"


fp = open("exam-report.csv")
reader = csv.DictReader(fp)

students = []
for line in reader:
    students.append([line["name"], line["id"], line["sis_id"]])

session = requests.Session()
cookies = [x.split('=',maxsplit=1) for x in CANVASCOOKIESTR.split("; ")]

for name,value in cookies:
    session.cookies.set(name, value)

for name, canvas_id, sis_id in students:
    print(name, canvas_id, sis_id)

    with open(f"responses/{sis_id}.html","w") as fp:
        fp.write(session.get(specific_path.format(USER_ID=canvas_id)).text)

