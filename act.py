i = input("Enter y if you if you have medical cause otherwise enter n ")
A = int(input("Enter your attendence"))

if i == 'y':
    print("you are elligible")
else:
    if A >= 75:
        print("you are elligible")
    else:
        print("you are not elligible")    
            