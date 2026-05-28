# 1
def calc(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b if b != 0 else "Диления на ноль не допускается"
    else:
        return "Неизвестная операция"
    
# 2
last_digit = lambda x: abs(x) % 10

print(last_digit(123))   
print(last_digit(-456))

# 3
numbers = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, numbers))
print(squares)  # [1, 4, 9, 16, 25]

# 4
words = ["apple", "banana", "cherry", "kiwi", "orange"]
long_words = list(filter(lambda w: len(w) > 5, words))
print(long_words)  # ['banana', 'cherry', 'orange']

# 5
students = [
    {"name": "Ivan", "age": 18},
    {"name": "Olya", "age": 20},
    {"name": "Max", "age": 17}
]
sorted_students = sorted(students, key=lambda x: x["age"])
print(sorted_students)