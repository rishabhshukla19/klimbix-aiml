#question 1
# n= int (input ("Enter Number:"))

# if (n%2==0):
#     print(n,"=","the number is even.")
# elif(n%2!=0):
#     print(n,"=","the number is odd.")
# else:
#     print(n,"=","the number is neither even nor odd.")

#question 2(multiplication table)

# n= int(input("Enter number to print multiplication table:"))

# for i in range(1, 11):
#     print(n, "x", i, "=", n*i)

#question 3(sum of all number from 1 to n)


# n=int (input ("Enter the number :"))
# sum=0
# for i in range(1 ,n+1):
#     sum+=i
# print("Sum of all numbers from 1 to", n, "is:", sum)

#question 4(number guessing game )

print("You have to guess the number between 1 to 100")

guess=int(input("Guess the number:"))
x=40

while guess!=x:
    if guess<x:

        print("Too low! Try again.")
    elif guess>x:
        print("Too high! Try again.")
        
  
    guess=int(input("Guess the number:"))

print("correct!")

