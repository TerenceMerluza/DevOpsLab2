def calculate_bmi(height, weight):
    print("Height = " + height)
    print("Weight = " + weight)
calculate_bmi(weight="57", height="1.73")
calculate_bmi(weight=57, height=1.73)

def calculate_bmi2(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))
    bmi = weight/(height*height)
    print(bmi)
    if bmi < 18.5:
        print("underweight")
    elif bmi <= 25.0 and bmi > 18.5:
        print("normal weight")
    else:
        print("overweight")
calculate_bmi2(weight=57, height=1.73)