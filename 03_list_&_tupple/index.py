# Ques 1

"""
movie = []
movie1 = input("enter 1st movie")
movie2 = input("enter 2nd movie")
movie3 = input("enter 3rd movie")

movie.append(movie1)
movie.append(movie2)
movie.append(movie3)

print(movie)
"""

# Ques 2

list = [1,2,3,2,1]
list_copy = list.copy()
list_copy.reverse()

if(list_copy == list):
    print("palindrome")
else:
    print("Not pelindrome")    


# Ques 3

tup = ("C","D","A","A", "B", "B", "A", "A")

print(tup.count("A"))

# Ques 3

list = ["C","D","A","A", "B", "B", "A", "A"]
list.sort()
print(list)