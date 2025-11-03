def display_main_menu():
    print("Enter some numbers separated by commas (e.g. 5, 67, 32)")

def get_user_input():
    print("getting user input")
    #input() function allows user input
    user_input = input() #define user input
    inputList = user_input.split(",") #split() method splits a string into a *LIST*, separator defined as ","
    floatList = [float(num.strip()) for num in inputList]
    #loops through every element "num" in inputList
    #float() converts string to float and .strip() removes spaces around the number
    return[floatList]

def calc_average_temperature(floatList):
    print("calculating average temperature")
    sum = 0
    i = 0
    #loops all numbers in list and sums them and counts them
    for num in floatList:
        sum += num
        i += 1
    average = sum/i
    return[average]

def find_min_max(floatList):
    print("finding min temp and max temp")
    min = floatList[0]
    max = floatList[0]
    for num in floatList:
        if num < min:
            min = num
        if num > max:
            max = num
    return[int(min), int(max)]

def sort_temperature(floatList):
    print("sorting temperatures")
    sortedList = floatList.sort()
    return[sortedList]

def calc_median_temperature(sortedList):
    print("calculating median temperature")
    listnumbers = len(sortedList)
    if listnumbers%2==1:
        median=sortedList[listnumbers/2]
    else:
        middle1=sortedList[int(listnumbers/2)+1]
        middle2=sortedList[int(listnumbers/2)-1]
        median=(middle1+middle2)/2
    return[median]

def main():
    print("ET0735 (DevOps for AIoT) - Lab 2 - Introduction to Python")
    display_main_menu()

if __name__ == "__main__":
    main()