# task 3:

number = int(input("Enter a number: "))

count = 0

while count < number:
    count += 1
    
    if count % 2 == 0:
        print(count, "this number is even")
    elif count % 2 == 1:
        print(count, "this number is odd")    