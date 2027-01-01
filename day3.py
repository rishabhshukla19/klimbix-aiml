#question 1:
# def is_even(num):
#     if num % 2 == 0:
#         return True
#     else:
#         return False

# print (is_even(4))
# print (is_even(7))

#question 2:
# def max_of_three(a, b, c):
#     if a >= b and a >= c:
#         return a
#     elif b >= a and b >= c:
#         return b
#     else:
#         return c

# print (max_of_three(1, 2, 3))
# print (max_of_three(10, 5, 8))

#question 3:
# f = open("goals.txt", "w")
# f.write("My goals are:\n")
# f.write(input("Enter your first goal: ") + "\n")
# f.write(input("Enter your second goal: ") + "\n")
# f.write(input("Enter your third goal: ") + "\n")
# f.close()

# f = open("goals.txt", "r")
# content = f.read()
# print(content)
# f.close()

#question 4:(safe divider)
try:
    n = int(input("Enter a number: "))
    result = 10 / n
except ValueError:
    print("That's not a number")
except ZeroDivisionError:
    print("Can't divide by zero")
else:
    print(result)       
finally:
    print("Done")
