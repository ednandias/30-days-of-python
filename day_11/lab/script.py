from math import pi, sqrt
import keyword

"""
================================================================================

                                  LEVEL 1

================================================================================
"""

# 1. Declare a function add_two_numbers. It takes two parameters and it returns a sum.
def lets_sum(a: int, b: int):
  return a + b

print(lets_sum(5,5))

# 2. Area of a circle is calculated as follows: area = π x r x r. Write a function that calculates area_of_circle.
def area_of_circle(radius):
  return pi * radius * radius

print(area_of_circle(50))

# 3. Write a function called add_all_nums which takes arbitrary number of arguments and sums all the arguments. Check if all the list items are number types. If not do give a reasonable feedback.
def add_all_nums(*args):
  total = 0

  for i in args:
    if type(i) != int:
      return f"Argument #{args.index(i) + 1} should be a number!"
    else:
      total += i

  return total

print(add_all_nums(10,20,30))

# 4. Temperature in °C can be converted to °F using this formula: °F = (°C x 9/5) + 32. Write a function which converts °C to °F, convert_celsius_to-fahrenheit.
def convert_celsius_to_fahrenheit(celsius):
  return (celsius * 9/5) + 32

print(convert_celsius_to_fahrenheit(32))

# 5. Write a function called check-season, it takes a month parameter and returns the season: Autumn, Winter, Spring or Summer.
autumn = ['September', 'October', 'November']
winter = ['December', 'January', 'February']
spring = ['March', 'April', 'May']
summer = ['June', 'July', 'August']

def check_season(month: str):
  month = month.capitalize()

  if month in autumn:
    return 'Autumn!'
  elif month in winter:
    return 'Winter!'
  elif month in spring:
    return 'Spring!'
  elif month in summer:
    return 'Summer!'
  else:
    return 'Invalid month!'

print(check_season('february'))    

# 6. Write a function called calculate_slope which return the slope of a linear equation
def calculate_slope(a: list, b: list):
  x1 = a[0]
  y1 = a[1]

  x2 = b[0]
  y2 = b[1]

  return (y2 - y1) / (x2 - x1)

print(f"the slope is {calculate_slope([2,3], [4,7])}")

# 7. Quadratic equation is calculated as follows: ax² + bx + c = 0. Write a function which calculates solution set of a quadratic equation, solve_quadratic_eqn.
def solve_quadratic_eqn(a,b,c):
  # Delta = b^2 - 4ac
  if a == 0:
    raise ValueError('a cannot be zero')

  delta = b ** 2 - 4 * a * c

  if delta < 0:
    return []
  elif delta == 0:
    return [-b / (2 * a)]
  else:
    x1 = (-b + sqrt(delta)) / (2 * a)
    x2 = (-b - sqrt(delta)) / (2 * a)
    return [x1, x2]

print(solve_quadratic_eqn(1,-5,6))

# 8. Declare a function named print_list. It takes a list as a parameter and it prints out each element of the list.
def print_list(list):
  for item in list:
    print(item)

print_list(['Ednan', 'Vitor', 'Beatryz', 'Bianca'])

# 9. Declare a function named reverse_list. It takes an array as a parameter and it returns the reverse of the array (use loops).
def reverse_list(items: list):
  return list(items.__reversed__())

print(reverse_list([1,2,3,4,5]))
print(reverse_list([50,40,30,20,10]))

# 10. Declare a function named capitalize_list_items. It takes a list as a parameter and it returns a capitalized list of items
def capitalize_list_items(items: list):
  capitalized = []

  for i in items:
    capitalized.append(str(i).capitalize())

  return capitalized

print(capitalize_list_items(['ednan', 'brenner', 'lucas', 'romilson']))

# 11. Declare a function named add_item. It takes a list and an item parameters. It returns a list with the item added at the end.
def add_item(items: list, item):
  items.append(item)

  return items

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(add_item(food_stuff, 'Meat')) 

numbers = [2, 3, 7, 9]
print(add_item(numbers, 5)) 

# 12. Declare a function named remove_item. It takes a list and an item parameters. It returns a list with the item removed from it.
def remove_item(items: list, item):
  items.remove(item)

  return items

food_stuff = ['Potato', 'Tomato', 'Mango', 'Milk']
print(remove_item(food_stuff, 'Mango'))  # ['Potato', 'Tomato', 'Milk'];
numbers = [2, 3, 7, 9]
print(remove_item(numbers, 3))  # [2, 7, 9]

# 13. Declare a function named sum_of_numbers. It takes a number parameter and it adds all the numbers in that range.
def sum_of_numbers(n: int):
  nums = []

  for i in range(1, n + 1):
    nums.append(i)

  return sum(nums)

print(sum_of_numbers(5))  # 15
print(sum_of_numbers(10)) # 55
print(sum_of_numbers(100)) # 5050

# 14. Declare a function named sum_of_odds. It takes a number parameter and it adds all the odd numbers in that range.
def sum_of_odds(n: int):
  nums = []

  for i in range(1, n + 1):
    if (i % 2 != 0):
      nums.append(i)

  return sum(nums)

# 15. Declare a function named sum_of_even. It takes a number parameter and it adds all the even numbers in that - range.
def sum_of_even(n: int):
  nums = []

  for i in range(1, n + 1):
    if (i % 2 == 0):
      nums.append(i)

  return sum(nums)

print(sum_of_odds(5))
print(sum_of_even(5))

"""
================================================================================

                                  LEVEL 2

================================================================================
"""

# 1. Call your function factorial, it takes a whole number as a parameter and it return a factorial of the number
def factorial(num: int):
  result = 1

  for i in range(1, num + 1):
    result *= i

  return result

print(factorial(0))
print(factorial(1))
print(factorial(2))
print(factorial(3))
print(factorial(4))
print(factorial(5))

# 2. Call your function is_empty, it takes a parameter and it checks if it is empty or not
def is_empty(value):
  if isinstance(value, (str, list, dict, tuple)):
    return len(value) == 0
  
  return False

print(is_empty(""))
print(is_empty([]))
print(is_empty({}))
print(is_empty(()))
print(is_empty(None))
print(is_empty(0))
print(is_empty("Python"))
print(is_empty([1,2]))

# 3. Write different functions which take lists. They should calculate_mean, calculate_median, calculate_mode, calculate_range, calculate_variance, calculate_std (standard deviation).

# média
data = [10,20,30]
def calculate_mean(numbers: list):
  if (len(numbers) == 0):
    raise ValueError('A lista não pode ser vazia.')
  
  return sum(numbers) / len(numbers)

print(f"A média é {calculate_mean(data)}")

# mediana
data = [2, 4, 8, 10]
def calculate_median(numbers: list):
  if (len(numbers) == 0):
    raise ValueError('A lista não pode ser vazia.')

  sortered = sorted(numbers)

  if (len(sortered) % 2 == 0):
    b_index = len(sortered) // 2
    a_index = (len(sortered) // 2) - 1

    b = sortered[b_index]
    a = sortered[a_index]

    return (a + b) / 2
  else:
    index = len(sortered) // 2

    return sortered[index]

print(f"A mediana é {calculate_median(data)}")

# moda
data = [1,1,2,3,3]
def calculate_mode(numbers: list):
  if (len(numbers) == 0):
    raise ValueError('A lista não pode ser vazia.')

  obj = dict()
  mode: list[int] = []

  for i in sorted(set(numbers)):
    obj[i] = numbers.count(i)

  maximum = max(obj.values())

  for key, value in obj.items():
    if value == maximum:
      mode.append(key)
            
  return mode

print(f"A moda é {calculate_mode(numbers)}")

# range
data = [2, 4, 8, 10, 20]
def calculate_range(numbers: list):
  if (len(numbers) == 0):
    raise ValueError('A lista não pode ser vazia.')

  maximum = max(numbers)
  minimum = min(numbers)

  return maximum - minimum

print(f"A amplitude é {calculate_range(data)}")

# variação
data = [4, 5, 6]
def calculate_variance(numbers: list):
  if (len(numbers) == 0):
    raise ValueError('A lista não pode ser vazia.')

  media = calculate_mean(numbers)

  results = []

  for i in numbers:
    diff = (i - media) ** 2

    results.append(diff)

  variacao = sum(results) / len(results)

  return variacao

print(f"A variação é {calculate_variance(data)}")

# desvio padrão
def calculate_std(variacao):
  return sqrt(calculate_variance(variacao))

print(f"O desvio padrão é {calculate_std(data)}")

# 4. Write a function called greet which takes a default argument, name. If no argument is supplied it should print "Hello, Guest!", otherwise it should greet the person by name.
def greet(name="Guest"):
  print(f"Hello, {name}!")

greet()
greet("Ednan")

# 5. Create a function called show_args to take an arbitrary number of named arguments and print their names and values. 
def show_args(**args):
  received = 'Received:'

  for key, value in args.items():
   received += f" {key}: {value}{'' if list(args).index(key) + 1 == len(list(args)) else ','}"

  return print(received)

show_args(name="Alice", age=30, city="New York")
show_args(name="Bob", pet="Fluffy, the bunny")

"""
================================================================================

                                  LEVEL 3

================================================================================
"""

# 1. Write a function called is_prime, which checks if a number is prime.
def is_prime(number: int): 
  if number <= 1:
    return False

  for i in range(2, number):
    if number % i == 0:
      return False 

  return True

print(is_prime(2))  # True
print(is_prime(7))  # True
print(is_prime(9))  # False
print(is_prime(1))  # False
print(is_prime(15)) # False  

# 2. Write a function which checks if all items are unique in the list.
def all_unique(numbers: list):
  for i in numbers:
    qtd = numbers.count(i)

    if qtd > 1:
      return False

  return True

print(all_unique([1, 2, 3, 4, 5]))
print(all_unique([1, 2, 3, 2, 5]))
print(all_unique(["a", "b", "c"]))
print(all_unique(["a", "b", "a"]))

# 3. Write a function which checks if all the items of the list are of the same data type.
def are_same_type(numbers: list):
  if len(numbers) == 0:
    raise ValueError('A lista não pode ser vazia.')

  first_type = type(numbers[0])

  for i in numbers[1:]: 
    if type(i) is not first_type:
      return False

  return True

print(are_same_type([1, 2, 3, '4']))

# 4. Write a function which check if provided variable is a valid python variable.
def is_valid_variable(name: str):
  return name.isidentifier() and not keyword.iskeyword(name)

print(is_valid_variable("username"))   # True
print(is_valid_variable("_private"))   # True
print(is_valid_variable("user123"))    # True
print(is_valid_variable("123user"))    # False
print(is_valid_variable("class"))      # False
print(is_valid_variable("user-name"))  # False

# 5.1 Create a function called the most_spoken_languages in the world. It should return 10 or 20 most spoken languages in the world in descending order
from data.countries_data import countries_data

def most_spoken_languages():
  spoken = dict()

  for country in countries_data:
    for language in country['languages']:
      spoken[language] = spoken.get(language, 0) + 1

  # O lambda recebe cada tupla e retorna seu segundo elemento, que representa a quantidade de países.
  result = sorted(spoken.items(), key=lambda item: item[1], reverse=True) 

  result_list = list()

  for i in result[:10]:
    result_list.append(i[0])

  return result_list

print(most_spoken_languages())

# 5.2 Create a function called the most_populated_countries. It should return 10 or 20 most populated countries in descending order.
def most_populated_countries():
 sorted_list = sorted(countries_data, key=lambda country: country.get('population'), reverse=True)

 result_list = [country.get('name') for country in sorted_list[:10]]

 return result_list
    
print(most_populated_countries())