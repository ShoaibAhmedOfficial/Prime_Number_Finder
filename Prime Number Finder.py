num = int(input("Enter a number: "))

# Prime numbers are greater than 1
if num > 1:
    # Check divisibility from 2 to num-1
    for i in range(2, num):
        if num % i == 0:
            print(num, "is NOT a prime number")
            break
    else:
        print(num, "is a PRIME number")
else:
    print("Prime numbers are greater than 1")
