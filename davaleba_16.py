# ## 1. JSON ფაილებთან მუშაობა (`dump` / `load`)

# შეინახეთ 3 სტუდენტის სია (`first_name: str`, `last_name: str`, `grades: list`) ფაილში `students.json`. გამოიყენეთ `encoding="utf-8"`, `ensure_ascii=False` და `indent=4`. შემდეგ წაიკითხეთ ეს ფაილი და დაბეჭდეთ თითოეული სტუდენტის სახელი და საშუალო ქულა.

# წაკითხვა გააკეთეთ ფუნქციით `load_json(path)`, რომელიც აბრუნებს ფაილის შიგთავსს. თუ ფაილი არ არსებობს, დააბრუნეთ ცარიელი სია `[]`. თუ ფაილი დაზიანებულია (`JSONDecodeError`), დაბეჭდეთ შეტყობინება და დააბრუნეთ `[]`. შეამოწმეთ ორივე შემთხვევა: არარსებული ფაილით და ხელით დაზიანებული ფაილით.

# **მაგალითი.** Python-ში სტუდენტები ასე გამოიყურება:

import json
from dataclasses import dataclass, asdict
from datetime import date, datetime

def load_json(path):
    """Return file content or [] if file is missing or damaged."""
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError as e:
        print(f"ფაილი {path} დაზიანებულია: {e}")
        return []

students = [
    {"first_name": "ნიკა", "last_name": "ბერიძე", "grades": [90, 85, 88]},
    {"first_name": "ანა", "last_name": "კვარაცხელია", "grades": [100, 95, 98]},
    {"first_name": "გიორგი", "last_name": "მაისურაძე", "grades": [70, 80, 75]},
]

with open("students.json", "w", encoding="utf-8") as f:
    json.dump(students, f, ensure_ascii=False, indent=4)

for s in load_json("students.json"):
    average = sum(s["grades"]) / len(s["grades"]) if s["grades"] else 0
    print(f"{s['first_name']} {s['last_name']}: {average:.2f}")

print(load_json("no_such_file.json"))

with open("broken.json", "w", encoding="utf-8") as f:
    f.write('[\n    {\n        "first_name": "ნიკა",\n        "last_name":')

print(load_json("broken.json"))

# ## 2. მორგებული Encoder (`JSONEncoder`, `cls=`)

# დაწერეთ `CustomSerializer`, რომელიც სერიალიზაციას უკეთებს:
# - `datetime` → ISO სტრიქონი (`datetime.datetime`);
# - `date` → ISO სტრიქონი (`datetime.date`);
# - `set` → დალაგებული სია.

# შეამოწმეთ ლექსიკონზე, სადაც სამივე ტიპია. შემდეგ შექმენით `order` ლექსიკონი (`id`, `created_at` როგორც `datetime`, `items` როგორც `set`, `total` როგორც `float`) და შეინახეთ `orders.json`-ში თქვენი encoder-ით (`json.dump(..., cls=...)`).

class CustomSerializer(json.JSONEncoder):
    def default(self, obj):
        # datetime is a subclass of date; both have isoformat()
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        if isinstance(obj, set):
            return sorted(obj)
        return super().default(obj)  # raises TypeError for other types
 
 
data = {
    "created": datetime(2026, 12, 16, 20, 37, 3),
    "birthday": date(1999, 5, 17),
    "tags": {"python", "json", "backend"},
}
print(json.dumps(data, cls=CustomSerializer))
 
order = {
    "id": 101,
    "created_at": datetime(2026, 12, 16, 20, 37, 3),
    "items": {"milk", "bread", "apple"},
    "total": 12.5,
}
with open("orders.json", "w", encoding="utf-8") as f:
    json.dump(order, f, cls=CustomSerializer, ensure_ascii=False, indent=4)

# ## 3. მორგებული Decoder (`object_hook`)

# დაწერეთ `object_hook` ფუნქცია, რომელიც ყველა სტრიქონს, რომლის გასაღებიც მთავრდება `_at`-ით (მაგ. `created_at`), გადააქცევს `datetime`-ად. სხვა მნიშვნელობები უცვლელი უნდა დარჩეს და არაფერი უნდა დაიბეჭდოს. წაიკითხეთ მე-2 ამოცანაში შენახული `orders.json` ამ hook-ით და დარწმუნდით, რომ `created_at` ისევ `datetime` ტიპისაა.

# **მაგალითი.** JSON, რომელსაც კითხულობთ:

def datetime_hook(d):
    for key, value in d.items():
        if key.endswith("_at") and isinstance(value, str):
            d[key] = datetime.fromisoformat(value)
    return d
 
 
with open("orders.json", encoding="utf-8") as f:
    loaded_order = json.load(f, object_hook=datetime_hook)
 
print(loaded_order)
print(type(loaded_order["created_at"]))

# ## 4. საკუთარი კლასები (`to_dict` / `from_dict`)

# შექმენით კლასი `Car` ატრიბუტებით `brand`, `model`, `year`, `price`. დაამატეთ `to_dict()`, `from_dict()` (`@classmethod`) და `__repr__()`. შემდეგ `Car` ობიექტების სია შეინახეთ ფაილში `cars.json` და წაიკითხეთ უკან `Car` ობიექტებად (`object_hook=Car.from_dict` ან სიის გავლით).

# **მაგალითი.** `Car("Toyota", "Camry", 2020, 18500.0).to_dict()` აბრუნებს ლექსიკონს:

class Car:
    def __init__(self, brand, model, year, price):
        self.brand = brand
        self.model = model
        self.year = year
        self.price = price
 
    def to_dict(self):
        return {"brand": self.brand, "model": self.model,
                "year": self.year, "price": self.price}
 
    @classmethod
    def from_dict(cls, d):
        return cls(d["brand"], d["model"], d["year"], d["price"])
 
    def __repr__(self):
        return f"Car({self.brand}, {self.model}, {self.year}, {self.price})"
 
 
cars = [Car("Toyota", "Camry", 2020, 18500.0), Car("BMW", "X5", 2022, 52000.0)]

with open("cars.json", "w", encoding="utf-8") as f:
    json.dump([car.to_dict() for car in cars], f, ensure_ascii=False, indent=4)
 
with open("cars.json", encoding="utf-8") as f:
    print(json.load(f, object_hook=Car.from_dict))

# ## 5. `dataclass`-ები და `asdict`

# შექმენით dataclass-ები `Course` (`title: str`, `credits: int`) და `Teacher` (`name: str`, `courses: list[Course]`). შექმენით `Teacher` ობიექტი 2 კურსით და გადაიყვანეთ JSON-ად `asdict`-ით. შემდეგ მიღებული JSON-დან ააწყვეთ `Teacher` ობიექტი ჩადგმული `Course` ობიექტებით, ხელით (კონსტრუქტორებით, `Student`/`Address` მაგალითის მსგავსად).

# **მაგალითი.** `asdict(teacher)` აბრუნებს ჩადგმულ ლექსიკონს:

@dataclass
class Course:
    title: str
    credits: int
 
 
@dataclass
class Teacher:
    name: str
    courses: list[Course]
 
 
teacher = Teacher("მარიამ ჯავახიშვილი",
                  [Course("Python", 6), Course("Databases", 5)])
 
text = json.dumps(asdict(teacher), ensure_ascii=False)
print(text)
 
raw = json.loads(text)
restored = Teacher(
    name=raw["name"],
    courses=[Course(title=c["title"], credits=c["credits"]) for c in raw["courses"]],
)
print(restored)