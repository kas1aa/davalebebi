# ### ამოცანა 1 - წიგნი

# შექმენით კლასი `Book`.

# **მოთხოვნები:**
# 1. `__init__` მეთოდმა უნდა მიიღოს და შეინახოს `title` (სათაური), `author` (ავტორი) და `pages` (გვერდების რაოდენობა);
# 2. მეთოდმა `info()` ეკრანზე უნდა გამოიტანოს ინფორმაცია წიგნის შესახებ;
# 3. შექმენით ორი განსხვავებული ობიექტი და ორივესთვის გამოიძახეთ `info()`.

class book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def info(self):
        print(f"{self.title} - {self.author} ({self.pages} გვერდი)")

book_1=book('ვეფხისტყაოსანი', 'შოთა რუსთაველი', 320)
book_1.info()
book_2=book('1984', 'ჯორჯ ორუელი', 328)
book_2.info()

# ### ამოცანა 2 - მართკუთხედი

# შექმენით კლასი `Rectangle`, რომელსაც აქვს ატრიბუტები `width` (სიგანე) და `height` (სიმაღლე).

# **მოთხოვნები:**
# 1. `area()` - აბრუნებს ფართობს;
# 2. `perimeter()` - აბრუნებს პერიმეტრს;
# 3. `is_square()` - აბრუნებს `True`-ს, თუ მართკუთხედი კვადრატია, წინააღმდეგ შემთხვევაში `False`-ს.

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

rectangle = Rectangle(4, 6)
print(f'მართკუთხედის ფართობი: {rectangle.area()}')       # 24
print(f'მართკუთხედის პერიმეტრი: {rectangle.perimeter()}')  # 20
print(f'მართკუთხედი კვადრატია: {rectangle.is_square()}')  # False


# ### ამოცანა 3 - სტუდენტი

# შექმენით კლასი `Student`.

# **მოთხოვნები:**
# 1. კლასის ატრიბუტი `university`, რომელიც საერთო იქნება ყველა სტუდენტისთვის;
# 2. ობიექტის ატრიბუტები: `name` (სახელი) და `grades` (ქულების სია, თავდაპირველად ცარიელი);
# 3. `add_grade(grade)` - სიას ამატებს ახალ ქულას. ქულა უნდა იყოს 0-დან 100-ის ჩათვლით, წინააღმდეგ შემთხვევაში გამოიტანეთ შესაბამისი შეტყობინება;
# 4. `average()` - აბრუნებს ქულების საშუალოს. თუ ქულები არ არის, აბრუნებს `0`-ს;
# 5. შექმენით ორი სტუდენტი და დარწმუნდით, რომ თითოეულს ქულების საკუთარი სია აქვს.

class Student:
    university = "თბილისის სახელმწიფო უნივერსიტეტი"

    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 0 <= grade <= 100:
            self.grades.append(grade)
        else:
            print("ქულა უნდა იყოს 0-დან 100-ის ჩათვლით.")

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)
    
student_1 = Student('გიორგი')
student_2 = Student('მარიამი')

student_1.add_grade(90)
student_1.add_grade(80)
student_1.add_grade(100)

# student_2.add_grade(100)
# student_2.add_grade(92)

print(f'სტუდენტი: {student_1.name}, საშუალო ქულა: {student_1.average()}') # 90.0
print(f'სტუდენტი: {student_2.name}, საშუალო ქულა: {student_2.average()}') # 0

print(f'სტუდენტი: {student_1.name}, ქულები: {student_1.grades}')
print(f'სტუდენტი: {student_2.name}, ქულები: {student_2.grades}')

print(f'სტუდენტი: {student_1.name}, უნივერსიტეტი: {student_1.university}')
print(f'სტუდენტი: {student_2.name}, უნივერსიტეტი: {student_2.university}')

# > **მინიშნება:** ქულების სია შექმენით `__init__` მეთოდში. თუ მას კლასის ატრიბუტად აღწერთ, ყველა სტუდენტს ერთი საერთო სია ექნება.

# ---

# ### ამოცანა 4 - საბანკო ანგარიში

# შექმენით კლასი `BankAccount`, რომელსაც აქვს ატრიბუტები `owner` (მფლობელი) და `balance` (ბალანსი, ნაგულისხმევად `0`).

# **მოთხოვნები:**
# 1. `deposit(amount)` - ანგარიშზე თანხის შეტანა;
# 2. `withdraw(amount)` - ანგარიშიდან თანხის გამოტანა. თუ თანხა საკმარისი არ არის, გამოიტანეთ შეტყობინება და ბალანსი არ შეცვალოთ;
# 3. `show_balance()` - ეკრანზე გამოაქვს მფლობელის სახელი და ბალანსი;
# 4. ნულის ტოლი ან უარყოფითი თანხის შეტანა და გამოტანა დაუშვებელია.

class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"{amount} ლარი დაემატა ანგარიშს.")
        else:
            print("შეტანილი თანხა უნდა იყოს დადებითი.")

    def withdraw(self, amount):
        if amount <= 0:
            print("გამოსატანი თანხა უნდა იყოს დადებითი.")
        elif amount > self.balance:
            print("არასაკმარისი თანხა ანგარიშზე.")
        else:
            self.balance -= amount
            print(f"{amount} ლარი გაიტანეთ ანგარიშიდან.")


    def show_balance(self):
        print(f"{self.owner}: {self.balance} ლარი")


account = BankAccount('ნინო', 100)
account.deposit(50)
account.withdraw(500)   # არასაკმარისი თანხა
account.withdraw(70)
account.show_balance()  # ნინო: 80 ლარი
