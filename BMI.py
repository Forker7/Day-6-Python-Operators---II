weight = float(input("Enter Your Weight: "))
height = float(input("Enter Your Height: "))

bmi = weight/ (height**2)

if bmi<18.5:
    print("Your UnderWeight")

elif bmi<24.9:
    print("Your OverWeight")

else:
    print("Your NORMALLL")