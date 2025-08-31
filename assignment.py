# assignment 
# ======================
# FUNCTIONS & SCOPE TASKS
# ======================

# 1
'''def task1_sum_of_two_numbers(a, b):
    """
    Task 1:
    Write a function that accepts two numbers (a and b) as parameters
    and returns their sum.
    Test the function by calling it with different numbers.
    """
    pass


# 2
def task2_square_number(n):
    """
    Task 2:
    Write a function that accepts a number and returns its square.
    Example: square_number(5) → 25
    """
    pass


# 3
def task3_greet_user(name):
    """
    Task 3:
    Write a function that accepts a person's name as a parameter
    and prints a greeting message like: "Hello, John!"
    """
    pass


# 4
def task4_area_of_rectangle(length, width):
    """
    Task 4:
    Write a function that accepts the length and width of a rectangle
    and returns its area.
    Formula: area = length * width
    """
    pass


# 5
def task5_perimeter_of_square(side):
    """
    Task 5:
    Write a function that accepts the side length of a square
    and returns its perimeter.
    Formula: perimeter = 4 * side
    """
    pass


# 6
def task6_celsius_to_fahrenheit(celsius):
    """
    Task 6:
    Write a function that converts a temperature from Celsius to Fahrenheit.
    Formula: (celsius * 9/5) + 32
    """
    pass


# 7
def task7_find_max(a, b, c):
    """
    Task 7:
    Write a function that accepts three numbers as parameters
    and returns the largest number.
    """
    pass


# 8
def task8_even_or_odd(n):
    """
    Task 8:
    Write a function that accepts a number and returns
    "Even" if the number is even, and "Odd" if the number is odd.
    """
    pass


# 9
def task9_count_vowels(word):
    """
    Task 9:
    Write a function that accepts a word as a parameter
    and returns the number of vowels (a, e, i, o, u) in the word.
    Example: count_vowels("apple") → 2
    """
    pass


# 10
def task10_multiply_list(numbers):
    """
    Task 10:
    Write a function that accepts a list of numbers as a parameter
    and returns the product of all the numbers in the list.
    Example: multiply_list([1, 2, 3, 4]) → 24
    """
    pass


# 11
def task11_reverse_string(text):
    """
    Task 11:
    Write a function that accepts a string as a parameter
    and returns the string reversed.
    Example: reverse_string("hello") → "olleh"
    """
    pass


# 12
def task12_is_prime(n):
    """
    Task 12:
    Write a function that accepts a number as a parameter
    and returns True if the number is prime, otherwise False.
    """
    pass


# 13
def task13_scope_demo():
    """
    Task 13:
    Demonstrate local and global scope.
    Create a global variable, and then inside a function,
    create a local variable with the same name. Print both
    to show how local and global scope works.
    """
    pass


# 14
def task14_sum_list(numbers):
    """
    Task 14:
    Write a function that accepts a list of numbers
    and returns the sum of all the elements in the list.
    Do not use Python's built-in sum() function.
    """
    pass


# 15
def task15_average_of_list(numbers):
    """
    Task 15:
    Write a function that accepts a list of numbers
    and returns the average.
    Formula: average = sum of numbers / count of numbers
    """
    pass


# 16
def task16_factorial(n):
    """
    Task 16:
    Write a function that accepts a number and returns its factorial
    using a loop (not recursion).
    Example: factorial(5) → 120
    """
    pass


# 17
def task17_palindrome_check(word):
    """
    Task 17:
    Write a function that checks if a word is a palindrome.
    A palindrome reads the same forwards and backwards.
    Example: palindrome_check("madam") → True
    """
    pass


# 18
def task18_convert_minutes_to_hours(minutes):
    """
    Task 18:
    Write a function that accepts minutes as input
    and converts it into hours and minutes.
    Example: 130 minutes → "2 hour(s) 10 minute(s)"
    """
    pass


# 19
def task19_find_min(numbers):
    """
    Task 19:
    Write a function that accepts a list of numbers
    and returns the smallest number.
    Do not use Python's built-in min() function.
    """
    pass
'''
# 1.
def sum_num(a, b):

    return a + b
print(sum_num(5, 10))

# 2.
def square_of_num(p):

    return p ** 2
print(square_of_num(10))

# 3. Returns greeting message to given name
def get_greeting(first_name , last_name):
    return f"Hello! {first_name},{last_name}"

#now calling it
message = get_greeting("Dorcas", "Bhare")
print(message)

# 4.
def rectangle_area(length, width):
    return length * width
print(rectangle_area(8, 3))
# 5.
def perimeter_of_square(side):
    perimeter = 4 * side
    return perimeter
total = task5_perimeter_of_square(6)
print(total)


# 6.
def celsius_to_fahrenheit(celsius):
    calculate = (celsius * 9/5) + 32
    return calculate
total = task6_celsius_to_fahrenheit(8)
print(total)


# 7.
def find_max(a, b,c)
    numbers = [a,b,c]
    max = 0
    for num in numbers:
        if num > max:
            max = num
    return max
total = task7_find_max(6,50,20)
print(total)



# 8.
def even_or_odd(n):
    if n % 2 == 0:
        return "even"
    else:
        return "odd"
total = task8_even_or_odd(9)
print(total)


# 9.
def count_vowels(word):
    count = 0
    vowels = "a,e,i,o,u" 
    for character in word:
        if character.lower() in vowels:
            count += 1
    return count
total = task9_count_vowels("fantastic")
print(total)


# 10.
def multiply_list(numbers):
    total = 1
    for num in list1:
        total *= num
    return total
list1 = [1, 2, 5, 4]
total = task10_multiply_list(list1)
print(total)

    


# 11.
def reverse_string(text):
    return text[::-1]
total = task11_reverse_string("mark")
print(total)


# 12.
def is_prime(p):
    if p <= 1:
        return False
    for i in range(2, int(p**0.5) + 1):
        if p % i == 0:
            return False
    return True

total = is_prime(5)
print(total)

# 13.
trail = "i am global"
def scope_demo():
    local = "i am local"
    print(local)
task13_scope_demo()
print(trail)


# 14.
def sum_list(numbers):
    total = 0
    for num in numbers:
        total += num
    return total
total = sum_list([2,3,4,5,6,7,8,9,90,1])
print(total)


# 15.
def average_of_list(numbers):
    count_of_numbers = len(numbers)
    sum_of_numbers = 0
    for num in numbers:
        sum_of_numbers += num
    average = sum_of_numbers / count_of_numbers
    return average
total = average_of_list([2,3,5,10])
print(total)



# 16.
def factorial(n):
    factorial = 1
    for num in range(1, n + 1):
        factorial *= num
    return factorial
total = factorial(5)
print(total)


# 17.
def palindrome_check(word):
    w = word.lower()
    return w == w[::-1]
total = palindrome_check("madam")
print(total)

# 18.
def convert_minutes_to_hours(minutes):
    hours = minutes // 60
    minutes = minutes % 60
    total = f"the time is {hours} hour(s) {minutes} minute)s"
    return total
print(convert_minutes_to_hours(130))


# 19.
def find_min(numbers):
    min = numbers[0]
    for num in numbers:
        if num < min:
            min = num
    return min
print(task19_find_min([2,3,4,5,6,7,8]))
    


# 20.
def simple_interest(principal, rate, time):
    """
    Task 20:
    Write a function that calculates simple interest.
    Formula: (principal * rate * time) / 100
    """
    interest = (principal * rate * time) / 100
    return interest
total = simple_interest(20,13,7)
print(total)


# 21.
def calculator(a, b, operation):
    """
    Task 21:
    Write a function that works like a simple calculator.
    It should accept two numbers and an operation (+, -, *, /)
    and return the result.
    Example: calculator(4, 2, "+") → 6
    """
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b
    else:
        return f"invalid operation"
    
total = calculator(2,5,"+")
print(total)


# 22.
def string_length(text):
    """
    Task 22:
    Write a function that accepts a string
    and returns its length without using len().
    """
    count = 0
    for _ in text:
        count += 1
    return count
print(string_length("mark"))


# 23.
def grade_student(score):
    """
    Task 23:
    Write a function that accepts a score (0–100)
    and returns the grade based on this scale:
    A: 70–100
    B: 60–69
    C: 50–59
    D: 40–49
    E: 30–39
    F: 0–29
    """
    if score < 0 or score > 100:
        return "Invalid Score"
    if 70 <= score <= 100:
        return "A"
    elif 60 <= score <= 69:
        return "B"
    elif 50 <= score <= 59:
        return "C"
    elif 40 <= score <= 49:
        return "D"
    elif 30 <= score <= 39:
        return "E"
    else:
        return "F"
    
total = grade_student(90)
print(total)


# 24.
def swap_values(a, b):
    """
    Task 24:
    Write a function that accepts two values
    and returns them swapped.
    Example: swap_values(3, 7) → (7, 3)
    """
    swap = b,a
    return swap
print(swap_values(2,3))


# 25.
counter = 0
def scope_counter():
    """
    Task 25:
    Create a counter function that uses a global variable.
    Each time the function is called, it should increase
    the counter by 1 and print the current count.
    This demonstrates modifying global variables inside functions.
    """
    global counter
    counter += 1
    print(counter)
scope_counter()



# ================================
# ADDITIONAL 25 FUNCTION TASKS
# ================================

# 26.
def calculate_bmi(weight, height):
    """
    Task 26:
    Write a function that accepts weight (kg) and height (m),
    and returns the Body Mass Index (BMI).
    Formula: BMI = weight / (height^2)
    Round the result to 2 decimal places.
    """
    if height <= 0:
        return None
    bmi = weight / (height **2 )
    return round(bmi)
total = calculate_bmi(2,5)
print(total)


# 27.
def discounted_price(price, discount_percent):
    """
    Task 27:
    Write a function that accepts an item's price and discount percentage,
    and returns the final price after discount.
    Example: discounted_price(1000, 20) → 800
    """
    discount = (discount_percent / 100) * price
    fee_to_pay =  price - discount_percent
    return round(fee_to_pay)
total = discounted_price(1000, 20)
print(total)


# 28.
def movie_ticket_price(age):
    """
    Task 28:
    Write a function that determines ticket price based on age:
    - Age < 12: 500
    - 12 <= Age < 18: 700
    - 18 <= Age < 60: 1000
    - Age >= 60: 600
    Return the ticket price.
    """
    if age < 12:
        return 500
    elif age < 18:
        return 700
    elif age < 60:
        return 1000
    else:
        return 600
total = movie_ticket_price(8)
print(total)

# 29.
def shopping_total(prices):
    """
    Task 29:
    Write a function that accepts a list of item prices
    and returns the total cost of all items.
    """
    total = 0
    for price in prices:
        total += price
    return total
total = shopping_total([2,3,4,6,7,8,10])
print(total)


# 30.
def convert_to_seconds(hours, minutes, seconds):
    """
    Task 30:
    Write a function that accepts hours, minutes, and seconds
    and converts the entire time to total seconds.
    Example: 1h 1m 1s → 3661 seconds
    """
    total_seconds = (hours * 3600) + (minutes * 60) + seconds
    return total_seconds
total = convert_to_seconds(1,1,1)
print(total)

# 31.
def find_median(numbers):
    """
    Task 31:
    Write a function that accepts a list of numbers
    and returns the median value.
    (Hint: Sort the list first, then handle odd/even length cases.)
    """
    if not numbers:
        return None
    nums = sorted(numbers)
    n = len(nums)
    mid = n // 2
    if n % 2 == 1:
        return nums[mid]
    else:
        return (nums[mid - 1] + nums[mid]) / 2


# 32.
def parking_fee(hours):
    """
    Task 32:
    Write a function that calculates parking fees:
    - First 2 hours: 200 Naira flat
    - Every additional hour: 100 Naira
    Example: parking_fee(5) → 200 + 3*100 = 500
    """
    if hours <= 0:
        return 0
    if hours <= 2:
        return 200
    return 200 + (hours - 2) * 100
total = parking_fee(5)
print(total)

# 33.
def word_count(sentence):
    """
    Task 33:
    Write a function that accepts a sentence
    and returns the number of words in it.
    Example: "I love Python" → 3
    """
    words = sentence.split()
    return len(words)
total = word_count("I am a happy boy")
print(total)

# 34.
def capitalize_names(names):
    """
    Task 34:
    Write a function that accepts a list of names in lowercase
    and returns a new list with each name capitalized.
    Example: ["john", "mary"] → ["John", "Mary"]
    """

    return [name.capitalize() for name in names]
total = capitalize_names(["nary", "john"])
print(total)


# 35.
def student_pass_fail(score):
    """
    Task 35:
    Write a function that accepts a student's score
    and returns "Pass" if score >= 50, otherwise "Fail".
    """
    if score >= 50:
        return "Pass"
    else:
        return "Fail"
total = student_pass_fail(60)
print(total)


# 36.
def calculate_fine(days_late):
    """
    Task 36:
    Write a function that calculates library book fine:
    - First 5 days: 20 per day
    - 6–10 days: 50 per day
    - Beyond 10 days: 100 per day
    Example: calculate_fine(7) → 5*20 + 2*50 = 200
    """
    if days_late <= 0:
        return 0
    fine = 0
    if days_late <= 5:
        fine += days_late * 20
    elif days_late <= 10:
        fine += 5 * 20
        fine += (days_late - 5) * 50
    else:
        fine += 5 * 20
        fine += 5 * 50
        fine += (days_late - 10) * 100
    return fine
total = calculate_fine(7)
print(total)

# 37.
def convert_currency(amount, rate):
    """
    Task 37:
    Write a function that converts money from one currency to another
    using a given conversion rate.
    Example: convert_currency(100, 1500) → 150000
    """
    convert = amount * rate
    return convert
total = convert_currency(100,1500)
print(total)


# 38.
def gas_station_bill(liters, price_per_liter):
    """
    Task 38:
    Write a function that accepts the number of liters purchased
    and the price per liter, then returns the total cost.
    """
    total = liters * price_per_liter
    return total
total = gas_station_bill(6,1500)
print(total)


# 39.
def is_leap_year(year):
    """
    Task 39:
    Write a function that accepts a year and returns True if it is a leap year,
    otherwise False.
    Rule: Year divisible by 4 → leap year, but divisible by 100 → not leap,
    unless divisible by 400.
    """
    if year % 400 == 0:
        return True
    if year % 100 == 0:
        return False
    return year % 4 == 0
total = is_leap_year(2020)


# 40.
def password_strength(password):
    """
    Task 40:
    Write a function that checks password strength:
    - Length >= 8
    - Contains at least one digit
    - Contains at least one uppercase letter
    Return "Strong" if all conditions are met, otherwise "Weak".
    """
    length = len(password)

    if length <= 6:
        return "weak"
    if length >= 6 and length <= 10:
        return "medium"
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    
    if has_letter and has_digit:
        return "strong"
    else:
        return "medium"
total = password_strength("Methysekag1")
print(total)

# 41.
def shirt_order(quantity, price_per_shirt, discount_threshold=10, discount_rate=0.1):
    """
    Task 41:
    Write a function to calculate the total price of a shirt order.
    - If quantity >= discount_threshold, apply discount_rate.
    Example: shirt_order(12, 2000) → discounted price
    """
    total = quantity * price_per_shirt
    if quantity >= discount_threshold:
        total = total * (1 - discount_rate)
    return round(total, 2)
total = shirt_order(20,2000)
print(total)


# 42.
def find_mode(numbers):
    """
    Task 42:
    Write a function that finds the mode (most frequent number) in a list.
    If there are multiple modes, return any one of them.
    """
    pass


# 43.
def student_average(scores):
    """
    Task 43:
    Write a function that accepts a dictionary of subject:score
    and returns the student's average score.
    Example: {"math": 80, "english": 70} → 75.0
    """
    if not scores:
        return 0.0
    total = 0
    for subject in scores:
        total += scores[subject]
    return total / len(scores)
total = student_average({"math": 80, "english": 70})
print(total)

# 44.
def calculate_age(current_year, birth_year):
    """
    Task 44:
    Write a function that accepts current year and birth year,
    and returns the age.
    Example: calculate_age(2025, 2000) → 25
    """
    actual_age = current_year - birth_year
    return actual_age
total = calculate_age(2025,1890)
print(total)

# 45.
def salary_after_tax(salary, tax_rate=0.15):
    """
    Task 45:
    Write a function that calculates net salary after deducting tax.
    Example: salary_after_tax(100000) → 85000
    """
    total_salary = salary * (1 - tax_rate)
    return total_salary
total = task45_salary_after_tax(90000)
print(total)

# 46.
def water_bill(units):
    """
    Task 46:
    Write a function to calculate water bill based on units:
    - First 30 units → 50 per unit
    - Next 20 units → 75 per unit
    - Beyond 50 units → 100 per unit
    """
    if units <= 0:
        return 0.0
    bill = 0
    if units <= 30:
        bill += units * 50
    elif units <= 50:
        bill += 30 * 50
        bill += (units - 30) * 75
    else:
        bill += 30 * 50
        bill += 20 * 75
        bill += (units - 50) * 100
    return bill
total = water_bill(50)
print(total)


# 47.
def find_longest_word(sentence):
    """
    Task 47:
    Write a function that accepts a sentence
    and returns the longest word in it.
    Example: "I love programming" → "programming"
    """
    if not sentence:
        return ""

    words = sentence.split()
    longest = words[0]

    for w in words[1:]:
        if len(w) > len(longest):
            longest = w
    return longest

print(find_longest_word("I love programming"))

# 48.
def banking_withdraw(balance, withdraw_amount):
    """
    Task 48:
    Write a function to simulate ATM withdrawal.
    - If withdraw_amount <= balance, return new balance
    - Otherwise return "Insufficient funds"
    """
    if withdraw_amount <= balance:
        return balance - withdraw_amount
    return "Insufficient funds"
total = banking_withdraw(20000,5000)
print(total)

# 49.
def task49_calculate_grade_point(score):
    """
    Task 49:
    Write a function that converts score (0–100) into grade points:
    - 70–100 → 5
    - 60–69 → 4
    - 50–59 → 3
    - 45–49 → 2
    - 40–44 → 1
    - <40 → 0
    """
    if score < 0 or score > 100:
        return None
    if score >= 70:
        return 5
    elif score >= 60:
        return 4
    elif score >= 50:
        return 3
    elif score >= 45:
        return 2
    elif score >= 40:
        return 1
    else:
        return 0
total = calculate_grade_point(90)


# 50.
def weather_advice(temperature, raining):
    """
    Task 50:
    Write a function that gives advice based on weather:
    - If raining → "Take an umbrella"
    - Else if temperature > 30 → "Wear light clothes"
    - Else if temperature < 15 → "Wear a jacket"
    - Else → "Weather is fine"
    """
    if raining:
        return "Take an umbrella"
    elif temperature > 30:
        return "Wear light clothes"
    elif temperature < 15:
        return "Wear a jacket"
    else:
        return "Weather is fine"
total = weather_advice(40,"raining")
print(total)
print(rectangle_area(8,3))
