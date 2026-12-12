str1 = "Hello "
str2 = ("Zara")

result = str1 + str2

print(result)

str3 = ", welcome to Python programming"

result = result + str3

print(result)

print("First character:", result[0])

print("Last character:", result[-1])

print("First 5 characters:", result[:5])

print("Last 11 characters:", result[-11:])

print("Reversed string:", result[::-1])

print("Extracted word:", result[23:30])

strM = "Python beginner tutorial"

print("Uppercase:", strM.upper())

print("Lowercase:", strM.lower())

capitalized_str = strM.capitalize()

print("Capitalized:", capitalized_str)

print("Count of 't':", strM.count("t"))

print("Replaced string:", strM.replace("Python", "Machine Learning"))

t1 = (10, 20, 30)

t2 = (40, 50, 60)

t_combine = t1 + t2

print("t_combine:", t_combine)

t_repeat = t_combine * 3

print("Repeated 3 times:", t_repeat)

print("3rd element:", t_combine[2])

print("First three elements:", t_combine[:3])

print("Last three elements:", t_combine[-3:])