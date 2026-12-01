# ## საშინაო დავალება - გენერატორები

# ### ამოცანა 1 - ლუწი რიცხვები
# დაწერეთ გენერატორი `evens(n)`, რომელიც აბრუნებს ყველა ლუწ რიცხვს 0-დან `n`-ის ჩათვლით. შედეგი დაბეჭდეთ `for` ციკლით.

def evens(n):
    for number in range(0, n + 1):
        if number % 2 == 0:
            yield number


for num in evens(10):
    print(num)

# ### ამოცანა 2 - კენტი რიცხვების კვადრატები
# გენერატორ-გამოსახულების (generator expression) გამოყენებით გამოთვალეთ 1-დან 10-მდე კენტი რიცხვების კვადრატების ჯამი. სია (`[ ]`) არ შექმნათ.

result = sum(num ** 2 for num in range(1, 11) if num % 2 != 0)

print(result)

# ### ამოცანა 3 - გაერთიანება `yield from`-ით
# დაწერეთ გენერატორი `my_chain(*iterables)`, რომელიც `yield from`-ის გამოყენებით ერთმანეთის მიყოლებით აბრუნებს ყველა გადაცემული იტერირებადი ობიექტის ელემენტებს.

def my_chain(*iterables):
    for iterable in iterables:
        yield from iterable

print(list(my_chain([1, 2], (3, 4), "ab")))

# ### ამოცანა 4 - მეხსიერების შედარება
import sys

numbers_list = [num ** 2 for num in range(1, 100001)]

numbers_generator = (num ** 2 for num in range(1, 100001))

print("List memory:", sys.getsizeof(numbers_list), "bytes")
print("Generator memory:", sys.getsizeof(numbers_generator), "bytes")

# დაწერეთ კომენტარად, რატომ განსხვავდება ეს ორი რიცხვი ასე ძალიან.

# List comprehension წინასწარ ქმნის და მეხსიერებაში ინახავს ყველა გამოთვლილ რიცხვს
# Generator expression კი ყველა რიცხვს ერთდროულად არ ინახავს
# ის მნიშვნელობებს სათითაოდ ითვლის საჭიროების მიხედვით
# ამიტომ გენერატორი გაცილებით ნაკლებ მეხსიერებას იკავებს