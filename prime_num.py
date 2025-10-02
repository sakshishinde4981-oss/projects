num = int(input("Entre number : "))

#define flag vaariable
flag = False

if num == 1:
    print(f"This {num} is not prime number.")
elif num > 1:
    #check factors of number
    for i in range(2,num):
        if(num % i):
            #If factor is found, set flag to True  
            flag = True
            break

    #check if flag is True
if flag:
    print(f"{num} is not a prime number.")
else:
    print(f"{num} is prime number.")