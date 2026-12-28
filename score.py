score=int(input("enter your score"))

if score>=90:
    print("you got an A grade")
elif score>=80 and score<90:
    print("you got a B grade") 
elif score>=70 and score<80:
    print("you got a C grade")
elif score>=60 and score<70:
    print("you got a D grade")
else:
    print("you got an F grade")               