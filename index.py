

# parz tiv, calculator, random range game


# for num in range(2, 101):
#     prime = True

#     for i in range(2, num):
#         if num % i == 0:
#             prime = False
#             break

#     if prime:
#         print(num)

#######################


# a = float(input("First number: "))
# op = input("Operation: ")
# b = float(input("Second number: "))

# if op == "+":
#     print(a + b)
# elif op == "-":
#     print(a - b)
# elif op == "*":
#     print(a * b)
# elif op == "/":
#     print(a / b)

#######################

# import random

# number = random.randint(0, 10)

# while True:
#     n = int(input("Write the number: "))

#     if n == number:
#         print("You found it! ")
#         break



######################



# numbers = [1, 2, 2, 3, 4, 4, 5, 5, 5, 6]

# unique = set(numbers)

# for i in unique:
#     print(i)


# text = "apple banana apple orange banana apple"
# dict1 = {}

# for word in text.split():
#     if word in dict1:
#         dict1[word] += 1
#     else:
#         dict1[word] = 1

# print(dict1)



# scores = {
#     "John": 85,
#     "Mike": 92,
#     "Anna": 78,
#     "David": 95,
#     "Kate": 88
# }

# max = 0
# max_name = ""

# for key, value in scores.items():
#     if max < value:
#         max = value
#         max_name = key

# print(max_name, max)


# is_prime = True

# n = 8

# for i in range(2, n):
#     if n % i == 0:
#         is_prime = False
#         break


# if is_prime:
#     print(True)
# else:
#     print(False)


# text = "programming"

# dictionary = {}

# for i in text:
#     if i in dictionary:
#         dictionary[i] += 1
#     else:
#         dictionary[i] = 1

# print(dictionary)

# students = {
#     "Hayk": {
#         "Python": 90,
#         "Math": 85,
#         "English": 75
#     },
#     "Aram": {
#         "Python": 80,
#         "Math": 95,
#         "English": 90
#     },
#     "David": {
#         "Python": 95,
#         "Math": 75,
#         "English": 85
#     }
# }


# dicti = students.copy()
# #print(dicti)

# numbers = (1, 2, 3, 4)

# a, *b = numbers

# print(a, b)


#  def outer_func():
#      name = "Pythonista"
#      def inner_func():
#          print(f"Hello, {name}!")
#      return inner_func()


#  outer_func()

#  greeter = outer_func()
#  print(greeter)


# num = 99
# def f1():
#     global num
#     num = 88
#     def f2():
#         global num
#         print(num, end=" | ")
#         num = 77
#     f2()
#     print(num, end=" | ")
# f1()
# print(num)


# ls = ['habf', 'afnioa']


from functools import reduce

products = [
    {"name": "Laptop", "price": 450_000, "stock": 3},
    {"name": "Mouse", "price": 8_000, "stock": 0},
    {"name": "Monitor", "price": 120_000, "stock": 5},
    {"name": "Keyboard", "price": 18_000, "stock": 7},
]


def make_price_filter(min_price):
    def price_filter(product):
        return product["price"] >= min_price

    return price_filter


def apply_to_all(function, items):
    result = []

    for item in items:
        result.append(function(item))

    return result


def build_report(records, *, min_price=0):
    available = list(filter(lambda p: p["stock"] > 0, records))

    price_filter = make_price_filter(min_price)
    selected = list(filter(price_filter, available))

    available_names = list(map(lambda p: p["name"], selected))

    sorted_products = sorted(selected, key=lambda p: p["price"])
    sorted_names = list(map(lambda p: p["name"], sorted_products))

    prices = apply_to_all(lambda p: p["price"], selected)

    total = reduce(lambda a, b: a + b, prices, 0)

    cheapest = min(selected, key=lambda p: p["price"])["name"] if selected else None
    most_expensive = max(selected, key=lambda p: p["price"])["name"] if selected else None

    return {
        "available_names": available_names,
        "sorted_names": sorted_names,
        "prices": prices,
        "total": total,
        "cheapest": cheapest,
        "most_expensive": most_expensive,
    }


report = build_report(products, min_price=100_000)

print(report)