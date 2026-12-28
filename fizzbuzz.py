
choice=int(input("enter a number"))

def function(num):
    if num%3==0 and num%5==0:
        print("fizzbuzz")

    elif num%3==0:
        print("fizz")
    elif num%5==0:
        print("buzz")
    else:
        print("the number is not divisible by 3 or 5")        



function(choice)