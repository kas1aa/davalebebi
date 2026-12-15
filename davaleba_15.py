# # ლექცია 17 — საშინაო დავალება

# ### ამოცანა 1 — პროდუქტი საწყობში

# შექმენით კლასი `Product(name, price, stock=0)`. პროდუქტის სახელი შეინახეთ საჯარო ატრიბუტში `name`, ფასი და მარაგი კი კერძო ატრიბუტებში `__price` და `__stock`.

# 1. `price` თვისებას (`@property`) დაუმატეთ getter და setter. ფასი უნდა იყოს ნულზე მეტი. არასწორი ფასის მინიჭებისას გამოიწვიეთ `ValueError` და შეინარჩუნეთ ძველი ფასი. საწყისი ფასიც იმავე წესით შეამოწმეთ.
# 2. `stock` თვისებას უნდა ჰქონდეს მხოლოდ getter. საწყისი მარაგი უნდა იყოს მთელი არაუარყოფითი რიცხვი. არასწორი მნიშვნელობის შემთხვევაში გამოიწვიეთ `ValueError`.
# 3. მეთოდი `restock(quantity)` მარაგს ზრდის, ხოლო `sell(quantity)` ამცირებს. ორივე მეთოდმა უნდა მიიღოს მხოლოდ დადებითი მთელი რაოდენობა. არასწორი რაოდენობის ან არასაკმარისი მარაგის შემთხვევაში გამოიწვიეთ `ValueError`. მარაგი მხოლოდ წარმატებული ოპერაციისას შეცვალეთ.


class Product:
    def __init__(self, name, price, stock=0):
        self.name = name
        self.__price = None
        self.__stock = None
        self.price = price

        if type(stock) != int or stock < 0:
            raise ValueError("რაოდენობა უნდა იყოს არაუარყოფითი მთელი რიცხვი.")
        self.__stock = stock

    @property
    def price(self):
        return self.__price

    @price.setter
    def price(self, value):
        if not isinstance(value, (int, float)) or isinstance(value, bool) or value <= 0:
            raise ValueError("ფასი უნდა იყოს ნულზე მეტი.")
        self.__price = value

    @property
    def stock(self):
        return self.__stock

    def restock(self, quantity):
        if type(quantity) != int or quantity <= 0:
            raise ValueError("რაოდენობა უნდა იყოს დადებითი მთელი რიცხვი.")
        self.__stock += quantity

    def sell(self, quantity):
        if type(quantity) != int or quantity <= 0:
            raise ValueError("რაოდენობა უნდა იყოს დადებითი მთელი რიცხვი.")
        if quantity > self.__stock:
            raise ValueError("არ არის საკმარისი მარაგი გასაყიდად.")
        self.__stock -= quantity


product = Product("რვეული", 3, 10)
product.price = 4
product.restock(5)
product.sell(4)

print(f'ფასი: {product.price}$, მარაგი: {product.stock}')  # 4 11

# product.price = 0
# product.sell(12)

# product.price = 0  
# product.sell(12)

# ### ამოცანა 2 — ბიბლიოთეკის მასალები

# შექმენით საბაზო კლასი `LibraryItem(title)` და ორი მემკვიდრე კლასი, `Book` და `Magazine`.

# 1. `LibraryItem`-ში სათაური შეინახეთ `_title` ატრიბუტში. მეთოდმა `get_title()` სათაური უნდა დააბრუნოს.
# 2. `Book(title, author)`-ში სათაური დაამუშავეთ `super().__init__()`-ის გამოძახებით და დამატებით შეინახეთ `author`. მეთოდმა `book_info()` უნდა დააბრუნოს სათაური და ავტორი ფორმატით `სათაური — ავტორი`.
# 3. `Magazine(title, issue)`-შიც გამოიყენეთ `super().__init__()` და დამატებით შეინახეთ გამოცემის ნომერი `issue`. მეთოდმა `issue_info()` უნდა დააბრუნოს სათაური და ნომერი ფორმატით `სათაური №ნომერი`.
# 4. ორივე ობიექტზე გამოიძახეთ მემკვიდრეობით მიღებული `get_title()`. შემდეგ გამოიძახეთ თითოეული კლასისთვის დამატებული მეთოდი.

class LibraryItem:
    def __init__(self, title):
        self._title = title

    def get_title(self):
        return self._title
class Book(LibraryItem):
    def __init__(self, title, author):
        super().__init__(title)
        self.author = author

    def book_info(self):
        return f"{self.get_title()} — {self.author}"
class Magazine(LibraryItem):
    def __init__(self, title, issue):
        super().__init__(title)
        self.issue = issue

    def issue_info(self):
        return f"{self.get_title()} №{self.issue}"

book = Book("მთვარის მოტაცება", "კონსტანტინე გამსახურდია")
magazine = Magazine("მეცნიერება", 7)

print(book.get_title())       # მთვარის მოტაცება
print(magazine.get_title())   # მეცნიერება
print(book.book_info())       # მთვარის მოტაცება — კონსტანტინე გამსახურდია
print(magazine.issue_info())  # მეცნიერება №7


# ### ამოცანა 3 — მიტანის ღირებულება

# ონლაინ მაღაზიაში შეკვეთის მიღების სამივე ვარიანტისთვის დაწერეთ ღირებულების გამოთვლის წესი. შეკვეთის წონა კილოგრამებშია და შეგიძლიათ ჩათვალოთ, რომ ის დადებითია.

# 1. შექმენით საბაზო კლასი `Delivery`. მისმა მეთოდმა `cost(weight)` უნდა გამოიწვიოს `NotImplementedError`.
# 2. შექმენით სამი მემკვიდრე კლასი და თითოეულში გადაწერეთ (`override`) `cost(weight)` ისე, რომ დააბრუნოს თანხა ლარებში.
#    - `StandardDelivery` — 5 ლარი და დამატებით 2 ლარი თითო კილოგრამზე.
#    - `ExpressDelivery` — 10 ლარი და დამატებით 3 ლარი თითო კილოგრამზე.
#    - `Pickup` — 0 ლარი.
# 3. საბაზო კლასს დაუმატეთ `describe(weight)`, რომელიც დაბეჭდავს კლასის სახელს და `self.cost(weight)`-ის შედეგს. ეს მეთოდი სამივე მემკვიდრე კლასმა საბაზო კლასიდან უნდა მიიღოს.
# 4. სამი სხვადასხვა ობიექტი ერთ სიაში მოათავსეთ. ერთი ციკლით გამოიძახეთ `describe(2)` თითოეულზე, ტიპის შემოწმების გარეშე. იმავე ციკლში `cost(2)`-ის შედეგები შეკრიბეთ და ჯამი დაბეჭდეთ.

class Delivery:
    def cost(self, weight):
        raise NotImplementedError("მეთოდი უნდა გადაწეროთ მემკვიდრე კლასში.")

    def describe(self, weight):
        print(f"{self.__class__.__name__} — {self.cost(weight)} ლარი")

class StandardDelivery(Delivery):
    def cost(self, weight):
        return 5 + 2 * weight

class ExpressDelivery(Delivery):
    def cost(self, weight):
        return 10 + 3 * weight

class Pickup(Delivery):
    def cost(self, weight):
        return 0

deliveries = [StandardDelivery(), ExpressDelivery(), Pickup()]
weight = 2
total = 0

for delivery in deliveries:
    delivery.describe(weight)
    total += delivery.cost(weight)

# StandardDelivery — 9 ლარი
# ExpressDelivery — 16 ლარი
# Pickup — 0 ლარი
print(f"ჯამი — {total} ლარი")  # ჯამი — 25 ლარი