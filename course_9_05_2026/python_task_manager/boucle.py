# For loop example

def is_prime(n): 
    for i in range(2, n//2+1 ):
        if n % i == 0:
            return False
    return True


number = int(input("Enter a number: "))

i = 1
while i <= number:
    if(is_prime(i)):
        print(i)
    i += 1
    
    
for i in range( number):
    if(is_prime(i)):
        print(i)
