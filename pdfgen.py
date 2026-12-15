from bs4 import BeautifulSoup

import os
import subprocess
import requests
from dotenv import dotenv_values
import csv
import time

fp = open("exam-report.csv")
reader = csv.DictReader(fp)

code = []

sis_id_to_name = {}
for line in reader:
    sis_id_to_name[line["sis_id"]] = line["name"], line["id"]


count = 1
for file in os.listdir("responses"):

    sis_id = file.removesuffix(".html")
    name = sis_id_to_name[sis_id]
    typst_file = [
    f"""
#set page(margin:2em, height: auto)
#import "@preview/codly:2.0.0" as codly

#show raw.where(block: true): codly.new
#show: codly.lang-set_(display-name: false, display-icon: false)
#rect(inset:2em, width:100%)[#text(size:1.5em)[*STUDENT ID*: {sis_id}]]
#set text(size:0.8em)
#pagebreak()
"""]
    # dont format as python
    not_code = []
    # dont add a pagebreak after the quesiton
    grouped_questions = []
    skipped_question_numbers = []

    with open(f"responses/{sis_id}.html") as fp:

        soup = BeautifulSoup(fp.read(),features="html.parser")
        responses = soup.find_all("div", attrs={"class": "text"})

        for response in responses:
            newsoup = BeautifulSoup(str(response),features="html.parser")
            question_text = newsoup.find_all("div", attrs={"class": "question_text"})
            answer = newsoup.find("div", attrs={"class": "user_content quiz_response_text"})

            # Not all text divs contain quiz_response_text
            if answer:
                new_answer = ""
                if answer.children:
                    for child in answer.children:
                        if hasattr(child, "attrs") and "style" in child.attrs:
                            try:
                                # Depending on html formatting, intendation can be a html style parameter
                                num_pixels_pad_left = child.attrs["style"].removeprefix("padding-left: ").removesuffix("px;")
                                num_spaces = int(num_pixels_pad_left)//10
                                new_answer+=f" "*num_spaces
                            except:
                                print("FAILEDSTYLE",sis_id, child.attrs)
                                continue

                        newsoup2 = BeautifulSoup(str(child),features="html.parser")
                        for br in newsoup2.find_all("br"):
                            br.replace_with("\n")
                        child = newsoup2

                        new_answer+= child.get_text()

                # In typst, to include backticks in the raw block, your escape number of backticks
                # must be greater than the backtick number in the text to avoid prematurely exiting
                # the raw block
                num_backticks = new_answer.count("`")
                code_sep = 3 *'`' if num_backticks < 3 else '`' * (num_backticks+1)
                if count in not_code:
                    typst_file.append(f"\n== Question {count}\n{code_sep}\n{new_answer}\n{code_sep}\n")
                    if count not in grouped_questions:
                        typst_file[-1] += "#pagebreak()\n"
                else:
                    typst_file.append(f"\n== Question {count}\n{code_sep}python\n{new_answer}\n{code_sep}\n")
                    if count not in grouped_questions:
                        typst_file[-1] += "#pagebreak()\n"

                count +=1
                while count in skipped_question_numbers:
                    count += 1


    with open(f"generated/{name}.typ", "w") as fp:
        for line in typst_file:
            fp.write(line)
    subprocess.run(["typst","compile",f"generated/{name}.typ", f"generated/{name}.pdf"])
    print(name, "DONE")
    # subprocess.run(["rm",f"generated/{name}.typ"])

    count = 1
