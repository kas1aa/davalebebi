# ### ამოცანა 1 - ჩანაწერების ჟურნალი

# **ფაილი:** `journal.txt` (მას თქვენი პროგრამა თავად შექმნის)

# დაწერეთ პროგრამა, რომელიც მომხმარებლის ჩანაწერებს ფაილში ინახავს.

# **პროგრამის მუშაობის წესი:**
# 1. პროგრამა ციკლში სთხოვს მომხმარებელს ახალი ჩანაწერის შეყვანას;
# 2. თუ მომხმარებელი შეიყვანს სიტყვას `exit`, პროგრამა ასრულებს მუშაობას (თავად `exit` ფაილში არ იწერება);
# 3. ნებისმიერ სხვა შემთხვევაში შეყვანილი ტექსტი `journal.txt` ფაილს ემატება ახალ სტრიქონად;
# 4. პროგრამის ხელახლა გაშვებისას ძველი ჩანაწერები **არ უნდა წაიშალოს** - ახლები მათ ბოლოში უნდა დაემატოს.

while True:
    entry = input("შეიყვანეთ ჩანაწერი (გასასვლელად - exit): ")

    if entry.strip().lower() == "exit":
        print("პროგრამა დასრულდა.")
        break

    with open("journal.txt", "a", encoding="utf-8") as file:
        file.write(entry + "\n")


# ### ამოცანა 2 - პროდუქტების გაფილტვრა ფასის მიხედვით

# **ფაილი:** [products.csv](products.csv)

# **CSV სვეტები:** `name`, `category`, `price`

# დაწერეთ პროგრამა, რომელიც პროდუქტების სიიდან არჩევს მითითებულ ფასზე ძვირ პროდუქტებს.

# **პროგრამის მუშაობის წესი:**
# 1. წაიკითხეთ მონაცემები `products.csv` ფაილიდან;
# 2. სთხოვეთ მომხმარებელს მინიმალური ფასის შეყვანა;
# 3. აარჩიეთ მხოლოდ ის პროდუქტები, რომელთა ფასი (`price`) შეყვანილ ზღვარს **აღემატება** (ზღვრის ტოლი ფასი არ ითვლება);
# 4. შედეგი ჩაწერეთ ახალ ფაილში `filtered_products.csv`, იმავე სათაურების ხაზით;
# 5. თუ მომხმარებელი რიცხვის ნაცვლად სხვა რამეს შეიყვანს, გამოიტანეთ შესაბამისი შეტყობინება და ფასი თავიდან მოითხოვეთ.

import csv

while True:
    try:
        min_price = float(input("შეიყვანეთ მინიმალური ფასი: "))
        break
    except ValueError:
        print("შეცდომა! გთხოვთ, შეიყვანოთ რიცხვი.")

with open("products.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    filtered_products = []

    for product in reader:
        if float(product["price"]) > min_price:
            filtered_products.append(product)

with open("filtered_products.csv", "w", encoding="utf-8", newline="") as file:
    writer = csv.DictWriter(file, fieldnames = reader.fieldnames)

    writer.writeheader()
    writer.writerows(filtered_products)

print("გაფილტრული პროდუქტები შენახულია filtered_products.csv ფაილში.")

# ### ამოცანა 3 - კონტაქტების წიგნი

# **ფაილი:** [contacts.csv](contacts.csv)

# **CSV სვეტები:** `name`, `phone`, `email`

# დაწერეთ პროგრამა, რომლითაც მომხმარებელი შეძლებს კონტაქტების მართვას. პროგრამამ ეკრანზე უნდა გამოიტანოს მენიუ:

# ```
# 1. ყველა კონტაქტის ნახვა
# 2. კონტაქტის დამატება
# 3. კონტაქტის ძებნა სახელით
# 4. კონტაქტის წაშლა
# 5. გასვლა
# ```

# მოქმედების შესრულების შემდეგ მენიუ ხელახლა უნდა გამოჩნდეს, სანამ მომხმარებელი არ აირჩევს გასვლას.

import csv
import os
 
filename = "contacts.csv"
fieldnames = ["name", "phone", "email"]
 
 
def ensure_file_ready():
    if not os.path.exists(filename) or os.path.getsize(filename) == 0:
        with open(filename, "w", encoding="utf-8", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(fieldnames)
        return
 
    with open(filename, "rb+") as file:
        file.seek(-1, os.SEEK_END)
        if file.read(1) not in (b"\n", b"\r"):
            file.write(b"\n")
 
 
def read_contacts():
    with open(filename, "r", encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))
 
 
def print_contact(contact):
    print(
        f"სახელი: {contact['name']} | "
        f"ტელეფონი: {contact['phone']} | "
        f"ელ. ფოსტა: {contact['email']}"
    )
 
 
ensure_file_ready()
 
 
while True:
    print("\n--- კონტაქტების წიგნი ---")
    print("1. ყველა კონტაქტის ნახვა")
    print("2. კონტაქტის დამატება")
    print("3. კონტაქტის ძებნა სახელით")
    print("4. კონტაქტის წაშლა")
    print("5. გასვლა")
 
    choice = input("აირჩიეთ მოქმედება: ").strip()
 
# 1. **ყველა კონტაქტის ნახვა** - გამოიტანეთ ფაილში არსებული ყველა კონტაქტი ადვილად წასაკითხი ფორმით;
    if choice == "1":
        contacts = read_contacts()
 
        if len(contacts) == 0:
            print("კონტაქტები არ მოიძებნა.")
 
        for contact in contacts:
            print_contact(contact)
 
# 2. **კონტაქტის დამატება** - სთხოვეთ მომხმარებელს სახელი, ტელეფონის ნომერი და ელ. ფოსტა, შემდეგ კი ახალი კონტაქტი დაამატეთ ფაილში ისე, რომ არსებული კონტაქტები შენარჩუნდეს;
    elif choice == "2":
        name = input("შეიყვანეთ სახელი: ").strip()
        phone = input("შეიყვანეთ ტელეფონის ნომერი: ").strip()
        email = input("შეიყვანეთ ელ. ფოსტა: ").strip()
 
        if name == "":
            print("სახელი არ შეიძლება იყოს ცარიელი.")
        else:
            ensure_file_ready()
 
            with open(filename, "a", encoding="utf-8", newline="") as file:
                writer = csv.writer(file)
                writer.writerow([name, phone, email])
 
            print("კონტაქტი წარმატებით დაემატა.")
 
# 3. **კონტაქტის ძებნა სახელით** - სთხოვეთ მომხმარებელს სახელი და გამოიტანეთ შესაბამისი კონტაქტის მონაცემები. თუ ასეთი კონტაქტი არ არსებობს, გამოიტანეთ შესაბამისი შეტყობინება;
    elif choice == "3":
        search_name = input("შეიყვანეთ სახელი: ").strip()
 
        found = False
 
        for contact in read_contacts():
            if contact["name"].strip().lower() == search_name.lower():
                print_contact(contact)
                found = True
 
        if not found:
            print("ასეთი კონტაქტი ვერ მოიძებნა.")
 
# 4. **კონტაქტის წაშლა** - სთხოვეთ მომხმარებელს სახელი და წაშალეთ შესაბამისი კონტაქტი ფაილიდან. თუ სახელი ვერ მოიძებნა, გამოიტანეთ შესაბამისი შეტყობინება;
    elif choice == "4":
        delete_name = input("შეიყვანეთ წასაშლელი კონტაქტის სახელი: ").strip()
 
        contacts = read_contacts()
 
        new_contacts = [
            contact for contact in contacts
            if contact["name"].strip().lower() != delete_name.lower()
        ]
 
        if len(contacts) == len(new_contacts):
            print("ასეთი კონტაქტი ვერ მოიძებნა.")
 
        else:
            with open(filename, "w", encoding="utf-8", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=fieldnames)
 
                writer.writeheader()
                writer.writerows(new_contacts)
 
            print("კონტაქტი წარმატებით წაიშალა.")
 
# 5. **გასვლა** - დაასრულეთ პროგრამის მუშაობა.
    elif choice == "5":
        print("პროგრამა დასრულდა.")
        break
    
# თუ მომხმარებელი მენიუში არარსებულ ნომერს შეიყვანს, აცნობეთ ამის შესახებ და მენიუ თავიდან აჩვენეთ.
    else:
        print("არასწორი არჩევანი! გთხოვთ, აირჩიოთ 1-დან 5-მდე.")