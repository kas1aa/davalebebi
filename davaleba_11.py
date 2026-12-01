# ## 1. ფუნქცია როგორც ობიექტი

# ### ამოცანა 1.1 - ფუნქციების ლექსიკონი
# შექმენით ლექსიკონი, სადაც გასაღებებია `"add"` (მიმატება), `"sub"` (გამოკლება), `"mul"` (გამრავლება), `"div"` (გაყოფა), მნიშვნელობები კი შესაბამისი ფუნქციები. მომხმარებლისგან აიღეთ ორი რიცხვი და ოპერაციის სახელი, შემდეგ ლექსიკონიდან აირჩიეთ ფუნქცია და დაბეჭდეთ შედეგი.

def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

operations = {
    "add": add,
    "sub": sub,
    "mul": mul,
    "div": div
}

num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
operation = input("Choose operation (add, sub, mul, div): ")

if operation in operations:
    result = operations[operation](num1, num2)
    print("Result:", result)
else:
    print("Invalid operation")
# ---

# ## 2. დეკორატორები

# ### ამოცანა 2.1 - მისალმება
# დაწერეთ დეკორატორი `greet`, რომელიც ფუნქციის გამოძახებამდე ბეჭდავს `"Starting..."`-ს, გამოძახების შემდეგ კი `"Done!"`-ს. დეკორატორმა უნდა იმუშაოს ნებისმიერი რაოდენობის არგუმენტზე (`*args`, `**kwargs`) და უნდა დააბრუნოს ორიგინალი ფუნქციის შედეგი.

def greet(func):

    def wrapper(*args, **kwargs):
        print("Starting...")

        result = func(*args, **kwargs)

        print("Done!")

        return result

    return wrapper

@greet
def say_hello(name):
    return f"Hello, {name}!"

print(say_hello("Nika"))
# ### ამოცანა 2.2 - დროის გაზომვა
# დაწერეთ დეკორატორი `timer`, რომელიც ზომავს ფუნქციის შესრულების დროს (`time` მოდულით) და ბეჭდავს: `"<ფუნქციის სახელი> executed in 0.0123 seconds"`. გამოიყენეთ `@wraps`. გამოსაცდელად დაწერეთ ფუნქცია, რომელიც დიდ ციკლს ასრულებს.

import time
from functools import wraps

def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start = time.time()

        result = func(*args, **kwargs)

        end = time.time()

        execution_time = end - start

        print(f"{func.__name__} executed in {execution_time:.4f} seconds")

        return result

    return wrapper

@timer
def big_loop():
    total = 0

    for i in range(10_000_000):
        total += i

    return total

print(big_loop())
# ---

# ## 3. დეკორატორი პარამეტრით

# ### ამოცანა 3.1 - მინიმალური ასაკი
# დაწერეთ დეკორატორი `min_age(limit)`, რომელიც ამოწმებს ფუნქციის პირველ არგუმენტს (`age`). თუ ის `limit`-ზე ნაკლებია, ფუნქცია არ სრულდება და იბეჭდება `"Access denied"`.

def min_age(limit):

    def decorator(func):

        def wrapper(age):
            if age < limit:
                print("Access denied")
                return

            return func(age)

        return wrapper

    return decorator

@min_age(18)
def enter_club(age):
    print("Welcome!")

enter_club(20)
enter_club(15)

# ### ამოცანა 3.2 - ხელახლა ცდა
# დაწერეთ დეკორატორი `retry(times)`, რომელიც ფუნქციას ხელახლა გამოიძახებს, თუ ის შეცდომას (`Exception`) გამოიწვევს, მაქსიმუმ `times`-ჯერ. თუ ყველა ცდა წარუმატებელია, დაბეჭდეთ `"All attempts failed"`.

# გამოსაცდელად გამოიყენეთ ფუნქცია, რომელიც `random`-ის გამოყენებით ხან ვარდება, ხან არა (ნულზე გაყოფისას Python თავისით იწვევს `ZeroDivisionError`-ს):

import random

def retry(times):

    def decorator(func):

        def wrapper(*args, **kwargs):

            for attempt in range(times):

                try:
                    return func(*args, **kwargs)

                except Exception:
                    pass

            print("All attempts failed")
        return wrapper
    return decorator

@retry(5)
def random_division():
    number = random.randint(0, 3)

    print(f"Dividing 10 by {number}")

    result = 10 / number

    print(f"Result: {result}")

random_division()