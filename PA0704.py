#PA0704 - Use % to check if a number is even or odd

#Given the following python3 code

def repeating(n):


  if n == 0 or n == 1:
    return

  if n % 4 == 0:

    print("Ping", end=" ")

    repeating(n - 1)

  elif n % 2 == 0:

    print("Pong", end=" ")

    repeating(n - 2)

  elif n % 3 == 0:

    print("King", end=" ")

    repeating(n - 3)

  elif n % 5 == 0:

    print("Donkey", end=" ")

    repeating(n - 5)

  else:

    print("Kong", end=" ")

    repeating(n - 4)

# 1.1 What is the output if n = 13? 

repeating(13)

# 1.2 What is the output if n = 15?

repeating(15)

# 1.3  Provide a value for n such that the output begins with “Donkey” and repeating(n) gets called at least 3 times.

repeating(25)

# 1.4 Provide python 3 code for a function that determines if a number is even.

def is_even(n):
    return n % 2 == 0

# Example 
print(is_even(4)) 
print(is_even(7))  
print(is_even(0))

# 1.5 Provide python 3 code for a function that takes in an argument n, and determines if n is a prime number.

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

print(is_prime(2)) 
print(is_prime(15))
print(is_prime(17))