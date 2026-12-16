# ==========================================
# 30 Days Of Python: Day 11 - Functions
# Exemplos práticos (sem os exercícios)
# ==========================================

# ------------------------------------------
# 1. Function without Parameters
# ------------------------------------------
print("--- 1. Function without Parameters ---")


def generate_full_name():
    first_name = 'Asabeneh'
    last_name = 'Yetayeh'
    space = ' '
    full_name = first_name + space + last_name
    print(full_name)


generate_full_name()


def add_two_numbers():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    print(total)


add_two_numbers()


# ------------------------------------------
# 2. Function Returning a Value - Part 1
# ------------------------------------------
print("\n--- 2. Function Returning a Value - Part 1 ---")


def generate_full_name_return():
    first_name = 'Asabeneh'
    last_name = 'Yetayeh'
    space = ' '
    full_name = first_name + space + last_name
    return full_name


print(generate_full_name_return())


def add_two_numbers_return():
    num_one = 2
    num_two = 3
    total = num_one + num_two
    return total


print(add_two_numbers_return())


# ------------------------------------------
# 3. Function with Parameters
# ------------------------------------------
print("\n--- 3. Function with Parameters ---")

# Single Parameter
def greetings(name):
    message = name + ', welcome to Python for Everyone!'
    return message


print(greetings('Asabeneh'))


def add_ten(num):
    ten = 10
    return num + ten


print(add_ten(90))


def square_number(x):
    return x * x


print(square_number(2))


def area_of_circle(r):
    PI = 3.14
    area = PI * r ** 2
    return area


print(area_of_circle(10))


def sum_of_numbers(n):
    total = 0
    for i in range(n + 1):
        total += i
    return total


print(sum_of_numbers(10))   # 55
print(sum_of_numbers(100))  # 5050


# Two Parameters
def generate_full_name_params(first_name, last_name):
    space = ' '
    full_name = first_name + space + last_name
    return full_name


print('Full Name:', generate_full_name_params('Asabeneh', 'Yetayeh'))


def sum_two_numbers(num_one, num_two):
    total = num_one + num_two
    return total


print('Sum of two numbers:', sum_two_numbers(1, 9))


def calculate_age(current_year, birth_year):
    age = current_year - birth_year
    return age


print('Age:', calculate_age(2021, 1819))


def weight_of_object(mass, gravity):
    weight = str(mass * gravity) + ' N'
    return weight


print('Weight of an object in Newtons:', weight_of_object(100, 9.81))


# ------------------------------------------
# 4. Passing Arguments with Key and Value
# ------------------------------------------
print("\n--- 4. Passing Arguments with Key and Value ---")


def print_fullname(firstname, lastname):
    space = ' '
    full_name = firstname + space + lastname
    print(full_name)


print_fullname(firstname='Asabeneh', lastname='Yetayeh')


def add_two_numbers_kw(num1, num2):
    total = num1 + num2
    return total


print(add_two_numbers_kw(num2=3, num1=2))  # Order does not matter


# ------------------------------------------
# 5. Function Returning a Value - Part 2
# ------------------------------------------
print("\n--- 5. Function Returning a Value - Part 2 ---")

# Returning a string
def print_name(firstname):
    return firstname


print(print_name('Asabeneh'))


def print_full_name_ret(firstname, lastname):
    space = ' '
    full_name = firstname + space + lastname
    return full_name


print(print_full_name_ret(firstname='Asabeneh', lastname='Yetayeh'))


# Returning a number
def calculate_age_ret(current_year, birth_year):
    age = current_year - birth_year
    return age


print('Age:', calculate_age_ret(2019, 1819))


# Returning a boolean
def is_even(n):
    if n % 2 == 0:
        return True
    return False


print(is_even(10))  # True
print(is_even(7))   # False


# Returning a list
def find_even_numbers(n):
    evens = []
    for i in range(n + 1):
        if i % 2 == 0:
            evens.append(i)
    return evens


print(find_even_numbers(10))


# ------------------------------------------
# 6. Function with Default Parameters
# ------------------------------------------
print("\n--- 6. Function with Default Parameters ---")


def greetings_default(name='Peter'):
    message = name + ', welcome to Python for Everyone!'
    return message


print(greetings_default())
print(greetings_default('Asabeneh'))


def generate_full_name_default(first_name='Asabeneh', last_name='Yetayeh'):
    space = ' '
    full_name = first_name + space + last_name
    return full_name


print(generate_full_name_default())
print(generate_full_name_default('David', 'Smith'))


def calculate_age_default(birth_year, current_year=2021):
    age = current_year - birth_year
    return age


print('Age:', calculate_age_default(1821))


def weight_of_object_default(mass, gravity=9.81):
    weight = str(mass * gravity) + ' N'
    return weight


print('Weight of an object in Newtons:', weight_of_object_default(100))        # Earth
print('Weight of an object in Newtons:', weight_of_object_default(100, 1.62))  # Moon


# ------------------------------------------
# 7. Arbitrary Number of Arguments (*args)
# ------------------------------------------
print("\n--- 7. Arbitrary Number of Arguments ---")


def sum_all_nums(*nums):
    total = 0
    for num in nums:
        total += num
    return total


print(sum_all_nums(2, 3, 5))  # 10


# ------------------------------------------
# 8. Default and Arbitrary Number of Parameters
# ------------------------------------------
print("\n--- 8. Default and Arbitrary Number of Parameters ---")


def generate_groups(team, *args):
    print(team)
    for i in args:
        print(i)


generate_groups('Team-1', 'Asabeneh', 'Brook', 'David', 'Eyob')


# ------------------------------------------
# 9. Dictionary Unpacking (**)
# ------------------------------------------
print("\n--- 9. Dictionary Unpacking ---")


def greet(name, location):
    print("Hi there", name, "how is the weather in", location)


greet(name="Alice", location="New York")

my_dict = {"name": "Alice", "location": "New York"}
greet(**my_dict)


# ------------------------------------------
# 10. Arbitrary Number of Named Arguments (**kwargs)
# ------------------------------------------
print("\n--- 10. Arbitrary Number of Named Arguments ---")


def arbitrary_named_args(**args):
    print("I received an arbitrary number of arguments, totaling", len(args))
    print("They are provided as a dictionary in my function:", type(args))
    print("Let's print them:")
    for k, v in args.items():
        print(" * key:", k, "value:", v)


arbitrary_named_args(name="Asabeneh", country="Finland", city="Helsinki")


# ------------------------------------------
# 11. Function as a Parameter of Another Function
# ------------------------------------------
print("\n--- 11. Function as a Parameter of Another Function ---")


def square_number_pow(n):
    return n ** n


def do_something(f, x):
    return f(x)


print(do_something(square_number_pow, 3))  # 27
