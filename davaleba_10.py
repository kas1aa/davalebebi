# # Lecture 10 - Functions II: ამოცანები

# ## ამოცანა 1: პიცერიის შეკვეთა 🍕

# დაწერეთ ფუნქცია `make_order(customer, size, *toppings, **extras)`, რომელიც აყალიბებს პიცის შეკვეთას:

def make_order(customer, size, *toppings, **extras):
# - ზომის ფასი: small = 10, medium = 15, large = 20;
    prices = {
        'small': 10,
        'medium': 15,
        'large': 20
    }
    topping_prices = {
        'cheese': 2,
        'mushrooms': 2,
        'olives': 2,
        'ham': 2,
        'pepperoni': 2
    }
    drink_prices = {
        'Cola': 3,
        'Fanta': 3,
        'Water': 2
    }

    total = prices.get(size, 0)
# - თითო დანამატი = 2;
    total += len(toppings) * 2
# - `delivery=True` ამატებს 5-ს.
    if extras.get('delivery', False):
        total += 5

    drink = extras.get('drink', None)

    if drink:
        total += drink_prices.get(drink, 0)

    print("========== PIZZA ORDER ==========")
    print(f"Customer's name: {customer}")
    print(f"Pizza size: {size}")

    print("Toppings:")
    for topping in toppings:
        print(f"- {topping}")

    print("Extras:")
    for key, value in extras.items():
        print(f"- {key}: {value}")

    print("---------------------------------")
    print(f"Total price: {total} GEL")
    print("=================================")

    return total

# გამოიძახეთ ორი გზით:

customer = input("Enter your name: ").capitalize()
size = input("Choose size (small/medium/large): ").lower()
print("\nAvailable toppings: cheese, mushrooms, olives, ham, pepperoni")
chosen_toppings = input("Choose toppings: ").lower()

toppings = tuple(
    topping.strip().lower()
    for topping in chosen_toppings.split(' ')
    if topping.strip()
)

drink = input("Choose drink (Cola/Fanta/Water/None): ").capitalize()
delivery = input("Do you want delivery? (yes/no): ").lower()
delivery = delivery == 'yes'
note = input("Any special requests? (Press Enter to skip): ").lower()
make_order(customer,size,*toppings,
    drink=drink if drink != 'none' else None,
    delivery=delivery,
    note=note if note else 'No note'
)

toppings = ['cheese', 'mushrooms', 'ham']
extras = {'delivery': False, 'note': 'No onions'}

make_order('Luka', 'medium', *toppings, **extras)
# - `customer`: მომხმარებლის სახელი;
# - `size`: პიცის ზომა (`'small'`, `'medium'` ან `'large'`);
# - `*toppings`: ნებისმიერი რაოდენობის დანამატი (მაგ. `'cheese'`, `'mushrooms'`, `'olives'`);
# - `**extras`: დამატებითი პარამეტრები (მაგ. `delivery=True`, `drink='Cola'`, `note='No onions'`).

# ფუნქციამ უნდა დაბეჭდოს ლამაზად ფორმატირებული ჩეკი (ყველა დანამატი და დამატებითი პარამეტრი ცალკე ხაზზე) და დააბრუნოს საბოლოო ფასი.

# > **მინიშნება:** `**extras`-ში ნებისმიერი სახელის მქონე არგუმენტი მოხვდება და Python შეცდომას არ ამოაგდებს. ამიტომ ქივორდების (keyword) სახელები სწორად უნდა შეამოწმოთ `get` მეთოდით. მაგალითად, თუ დაწერეთ `delivary=True` და არა `delivery=True`, პროგრამა შეცდომის გარეშე იმუშავებს, მაგრამ მიტანის ფასს ვერ დაამატებს. `extras.get('delivery')` დააბრუნებს `None`-ს, თუ ასეთი გასაღები არ არსებობს (ან მეორე არგუმენტად მითითებულ მნიშვნელობას: `extras.get('delivery', False)`), ამიტომ `KeyError` არ მოხდება. იგივე ეხება `extras` ლექსიკონის გასაღებებს.

# ## ამოცანა 2: თამაშის ლიდერბორდი 🎮

# მოცემულია მოთამაშეების სია:


players = [
    {"nick": "ShadowWolf", "level": 42, "wins": 120, "losses": 30},
    {"nick": "PixelQueen", "level": 42, "wins": 95, "losses": 10},
    {"nick": "NoobMaster", "level": 7, "wins": 3, "losses": 40},
    {"nick": "DragonFly", "level": 58, "wins": 200, "losses": 100},
    {"nick": "CatLord", "level": 58, "wins": 150, "losses": 25},
]

# `sorted`-ისა და `lambda`-ს გამოყენებით დაბეჭდეთ:

# 1. **ლიდერბორდი**: ჯერ დონის (`level`) მიხედვით კლებადობით, თანაბარი დონის შემთხვევაში გამარჯვებების (`wins`) მიხედვით კლებადობით;
leaderboard=(sorted(players, key=lambda players: (players['level'], players['wins']), reverse=True))
print("Leaderboard of the players")
for player in leaderboard:
    print(player)
print("=================================")
# 2. **ყველაზე სტაბილური მოთამაშეები**: დალაგებული win rate-ის მიხედვით კლებადობით, სადაც `win rate = wins / (wins + losses)`;
stable_player=(sorted(players, key=lambda players: players['wins'] / (players['wins'] + players['losses']), reverse=True))
print("The most stable players according the win rate")
for player in stable_player:
    print(player)
print("=================================")

# 3. **ნიკების ტოპი**: ნიკები დალაგებული სიგრძის მიხედვით, ერთნაირი სიგრძის შემთხვევაში კი ანბანით.
top_nick=(sorted(players, key=lambda players: (len(players['nick']), players['nick'])))
print("Players sorted by the nickname length")
for player in top_nick:
    print(player)
# ## ამოცანა 3: მუსიკალური პლეილისტი 🎵

# მოცემულია სიმღერების სია. თითოეული სიმღერა არის ლექსიკონი, სადაც ხანგრძლივობა (`duration`) წამებშია მითითებული:

songs = [
    {"title": "Sunrise", "artist": "Luna", "duration": 215, "plays": 5400},
    {"title": "Midnight Drive", "artist": "Neon Pulse", "duration": 187, "plays": 12800},
    {"title": "Ocean Eyes", "artist": "Luna", "duration": 243, "plays": 9100},
    {"title": "Thunder", "artist": "Neon Pulse", "duration": 201, "plays": 7600},
    {"title": "Quiet Rain", "artist": "Mira", "duration": 156, "plays": 3200},
]


# **ნაბიჯი 1.** დაწერეთ ფუნქცია `show_playlist(name, *songs)`, რომელიც დაბეჭდავს პლეილისტის სახელს და სიმღერებს ნუმერაციით, მაგალითად:
def show_playlist(name, *songs):
    print(f"Playlist {name}")
# ნუმერაციისთვის გამოიყენეთ ცვლადი, რომელსაც ციკლში ყოველ ჯერზე 1-ით გაზრდით.
    number = 1
# გამოიძახეთ ფუნქცია სიის დაშლით:
    for song in songs:
        print(f"{number}. {song['title']} - {song['artist']} ({song['duration']}) sc")
        number += 1

show_playlist("My Playlist", *songs)


# **ნაბიჯი 2.** `sorted`-ისა და `lambda`-ს გამოყენებით დაალაგეთ სიმღერები ხანგრძლივობის მიხედვით ზრდადობით და გადაეცით `show_playlist`-ს (`Short First`).
short_first = sorted(songs, key=lambda song: song["duration"])

show_playlist("Playlist according to the length of the songs", *short_first)

# **ნაბიჯი 3.** დაალაგეთ სიმღერები მოსმენების (`plays`) მიხედვით კლებადობით (`reverse=True`), აიღეთ პირველი 3 სიმღერა (slice: `[:3]`) და გადაეცით `show_playlist`-ს (`Top 3`).
top_3 = sorted(songs, key=lambda songs: songs["plays"],reverse=True)[:3]

show_playlist("Top 3", *top_3)
# > **მინიშნება:** `lambda` ასე დაიწყეთ: `key=lambda song: song["duration"]`.
