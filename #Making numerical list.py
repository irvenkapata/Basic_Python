#Making numerical list
#Square is the list 
squares = []
# We create a loop with the Varaible "x" with range from 1-11.
for x in range(1, 11):
    squares.append(x**2)
    print(x)

#list comprehensions
squares = [x**2 for x in range(1,11)]
y = squares
print(y)