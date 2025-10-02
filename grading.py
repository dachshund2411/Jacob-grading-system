print("""----------------------------
WELCOME TO JACOBS PYTHON GRADING SYSTEM
----------------------------""")
input("")

while True:
    valid = False
    fails = 0

    while valid == False:
        mark = input("score: ")
        max_mark = input("total marks: ")
        try:
            mark = float(mark)
            max_mark = float(max_mark)
        except:
            fails += 1
            if fails == 1:
                print("you're an idiot")
            else: 
                print("thats not a number you idiot of a goblin")
        else:
            valid = True
        

    score = (mark/max_mark) * 100 



    if score > 100:
        grade = "Hmm Not Posssible"
    elif score == 100:
        grade = "Perfect"    
    elif score >= 90:
        grade = "A*"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    elif score >= 40:
        grade = "E"
    elif score >= 30:
        grade = "F"
    elif score >= 20:
        grade = "-F"
    elif score >= 10:
        grade = "-E"
    elif score >= 00:
        grade = "-D"
    elif score >= -10:
        grade = "-C"
    elif score >= -20:
        grade = "-B"
    elif score >= -30:
        grade = "-A"
    elif score >= -40:
        grade = "-A*"
    elif score >= -50:
        grade = "---A*"
    elif score >= -60:
        grade = "---A"
    elif score >= -70:
        grade = "---B"
    elif score >= -80:
        grade = "---C"
    elif score >= -90:
        grade = "---D"
    elif score >= -100:
        grade = "---E"

    layout = "{:.2f}"
    print (layout.format(score))

    print (grade)
 
