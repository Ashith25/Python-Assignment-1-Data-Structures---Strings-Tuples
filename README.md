# Python-Assignment-1-Data-Structures---Strings-Tuples
Strings (Concatenation, Slicing and Other methods) 

# Strings (Concatenation, Slicing and Other methods) :
# 1. String Concatenation:

str1 = "Hello "

str2 = ("Zara")

result = str1 + str2

print(result)

str3 = ", welcome to Python programming"

result = result + str3

print(result)

# 2. String Slicing and Indexing:


a. First character of the string

**print("First character:", result[0])**

 b. Last character of the string

**print("Last character:", result[-1])**

c. First 5 characters of the string

**print("First 5 characters:", result[:5])**

d. Last 11 characters of the string

**print("Last 11 characters:", result[-11:])**

e. String in reverse

**print("Reversed string:", result[::-1])**

f. Slice and print the word "Python"
**print("Extracted word:", result[23:30])**


# 3. String Methods:

**strM = "Python beginner tutorial"**

•	a. Convert the sentence to uppercase

**print("Uppercase:", strM.upper())**

•	b. Convert the sentence to lowercase
•	
**print("Lowercase:", strM.lower())**

•	 c. Use capitalize() and return the sentence to the original input form

**capitalized_str = strM.capitalize()**
**print("Capitalized:", capitalized_str)**

•	 d. Count the total number of occurrences of character 't'

**print("Count of 't':", strM.count("t"))**

•	 e. Replace all occurrences of "Python" with "Machine Learning"

**print("Replaced string:", strM.replace("Python", "Machine Learning"))**


# Tuples (Creation, Modification and Access) :

•	Create two tuples

**t1 = (10, 20, 30)**

**t2 = (40, 50, 60)**

•	 a. Concatenate the two tuples and store in t_combine

**t_combine = t1 + t2**

**print("t_combine:", t_combine)**

•	 b. Repeat the elements of t_combine 3 times

**t_repeat = t_combine * 3**

**print("Repeated 3 times:", t_repeat)**

•	c. Access the 3rd element from t_combine 

**print("3rd element:", t_combine[2])**

•	d. Access the first three elements from t_combine

**print("First three elements:", t_combine[:3])**

•	e. Access the last three elements from t_combine

**print("Last three elements:", t_combine[-3:])**
