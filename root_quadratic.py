import math

#Input coefficients
a = int(input("Entre coefficient of a : "))
b = int(input("Entre coefficient of b : "))
c = int(input("Entre coefficient of c : "))

#Calculate discriminant
discriminant =(b**2) - 4*(a*c)
print(discriminant)

#check if discriminant are positive ,negative or zero
if discriminant > 0:
    print("Two real and distinct roots : ")
    root1 = (-b + math.sqrt(discriminant)) / 2*a
    root2 = (-b - math.sqrt(discriminant)) / 2*a

    print(f"Root1 : {root1}")
    print(f"Root2 : {root2}")

elif discriminant == 0:
    print("One real root : ")
    root = -b / (2*a)    
    print(f"Root : {root}") 

else :
    print("Imaginary roots(not real roots) :")
    real_part = -b/2*a
    imaginary_part = math.sqrt(abs(discriminant)/(2*a))
    print(f"Root1 {real_part} + {imaginary_part}i")
    print(f"Root2 {real_part} - {imaginary_part}i")