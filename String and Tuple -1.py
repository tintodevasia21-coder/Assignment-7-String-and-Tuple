
# Get name from the user
name = input("Enter your Name: ")

# Concatenate two strings
str1 = "Hello "
str2 = name

result = str1 + str2

print(result)

# Concatenate the third string
str3 = ", welcome to Python programming"

final_result = result + str3

print(final_result)

# Create a string
text = "Hello Zara, welcome to Python programming"

# a. First character
print("First character:", text[0])

# b. Last character
print("Last character:", text[-1])

# c. First 5 characters
print("First 5 characters:", text[:5])

# d. Last 11 characters
print("Last 11 characters:", text[-11:])

# e. Reverse the string
print("Reverse:", text[::-1])

# f. Extract the word Python
print("Python:", text[23:29])

# Create a string
strM = "Python beginner tutorial"

# a. Convert to uppercase
print("Uppercase:", strM.upper())

# b. Convert to lowercase
print("Lowercase:", strM.lower())

# c. Capitalize the sentence
print("Capitalize:", strM.capitalize())

# d. Count occurrences of character 't'
print("Count of t:", strM.count('t'))

# e. Replace Python with Machine Learning
print("Replace:", strM.replace("Python", "Machine Learning"))


# Create two tuples
t1 = (10, 20, 30)
t2 = (40, 50, 60)

# a. Concatenate two tuples
t_combine = t1 + t2
print("Combined tuple:", t_combine)

# b. Repeat elements 3 times
print("Repeated tuple:", t_combine * 3)

# c. Access the 3rd element
print("Third element:", t_combine[2])

# d. Access first three elements
print("First three elements:", t_combine[:3])

# e. Access last three elements
print("Last three elements:", t_combine[-3:])
