# ## მომზადება

# ყველა ამოცანაში იმუშავებთ დროის გაზომვასთან, ამიტომ გამოიყენეთ `time.perf_counter()` (როგორც ლექციაზე). ამოცანების ნაწილი ინტერნეტთან მუშაობს და ნაწილი მხოლოდ პროცესორის დატვირთვას ეხება.

# - I/O ამოცანებისთვის (მოთხოვნები ქსელში) გამოიყენეთ საჯარო API `https://jsonplaceholder.typicode.com/posts/{id}`.
# - ყველა HTTP მოთხოვნას დაამატეთ `timeout=10`.
# - `multiprocessing`-ის კოდი ყოველთვის `if __name__ == '__main__':` ბლოკში ჩაწერეთ.
# - დროები თქვენს კომპიუტერზე განსხვავებული იქნება. მაგალითებში მოცემული რიცხვები მხოლოდ მიახლოებითია და მთავარია თანაფარდობა.

# ---

import threading
import time
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from contextlib import nullcontext

import requests

# ## 1. თანმიმდევრული და პარალელური მოთხოვნები (`ThreadPoolExecutor`)

# გამოიყენეთ საჯარო API **jsonplaceholder**: `GET https://jsonplaceholder.typicode.com/posts/{post_id}`. ის აბრუნებს JSON-ს ველებით `userId`, `id`, `title` და `body`.

# დაწერეთ ფუნქცია `fetch_post(post_id)`, რომელიც ზემოთ მითითებულ მისამართზე აგზავნის `GET` მოთხოვნას, ამოწმებს პასუხს `raise_for_status()`-ით და აბრუნებს პოსტის `title`-ს.


def fetch_post(post_id):
    response = requests.get(
        f'https://jsonplaceholder.typicode.com/posts/{post_id}', timeout=10)
    response.raise_for_status()
    return response.json()['title']


# გაზომეთ `id`-ები 1-დან 50-ის ჩათვლით შემდეგი ხუთი ვარიანტით:

# 1. თანმიმდევრულად, ჩვეულებრივი `for` ციკლით;
# 2. `ThreadPoolExecutor(max_workers=1)`-ით;
# 3. `ThreadPoolExecutor(max_workers=5)`-ით;
# 4. `ThreadPoolExecutor(max_workers=10)`-ით;
# 5. `ThreadPoolExecutor(max_workers=25)`-ით.

# ყველა პარალელური ვარიანტისთვის გამოიყენეთ `executor.map`. დარწმუნდით, რომ ყველა ვარიანტმა ერთსა და იმავე სათაურების სია დააბრუნა (იგივე თანმიმდევრობით). ბოლოს დაბეჭდეთ შედარების ცხრილი: თითოეული ვარიანტის დრო.

# **მაგალითი.**

# ```
# ვარიანტი                  დრო (წმ)
# თანმიმდევრული              12.84
# ThreadPool, workers=1      12.91
# ThreadPool, workers=5       2.74
# ThreadPool, workers=10      1.46
# ThreadPool, workers=25      0.78
# ```


def task1():
    post_ids = range(1, 51)
    results = []

    start = time.perf_counter()
    expected = []
    for post_id in post_ids:
        expected.append(fetch_post(post_id))
    results.append(('თანმიმდევრული', time.perf_counter() - start))

    for workers in (1, 5, 10, 25):
        start = time.perf_counter()
        with ThreadPoolExecutor(max_workers=workers) as executor:
            titles = list(executor.map(fetch_post, post_ids))
        results.append((f'ThreadPool, workers={workers}',
                        time.perf_counter() - start))
        assert titles == expected, 'სათაურების სიები არ ემთხვევა'

    print(f"{'ვარიანტი':<26}{'დრო (წმ)':>8}")
    for name, seconds in results:
        print(f'{name:<26}{seconds:>8.2f}')


# ---

# ## 2. `Lock`: უსაფრთხო საბანკო ანგარიში

# ერთი ანგარიშის მონაცემებს რამდენიმე thread ერთდროულად ცვლის და შედეგი შეიძლება არასწორი გამოვიდეს (`race condition`).

# შექმენით კლასი `BankAccount`:
# - `__init__(self, balance=0)` ინახავს ბალანსს;
# - `deposit(self, amount)` ბალანსს ზრდის;
# - `withdraw(self, amount)` ბალანსს ამცირებს და თუ თანხა არ ეყოფა, იწვევს `ValueError`-ს.

# ორივე მეთოდში ბალანსის შეცვლა დაწერეთ სამ ნაბიჯად, რათა `race condition` ნათლად გამოჩნდეს:

# ```python
# current = self.balance
# time.sleep(0.0001)
# self.balance = current + amount
# ```


class BankAccount:
    def __init__(self, balance=0, use_lock=True):
        self.balance = balance
        # use_lock=False გვჭირდება მხოლოდ race condition-ის საჩვენებლად
        self._lock = threading.Lock() if use_lock else nullcontext()

    def deposit(self, amount):
        with self._lock:
            current = self.balance
            time.sleep(0.0001)
            self.balance = current + amount

    def withdraw(self, amount):
        with self._lock:
            current = self.balance
            if current < amount:
                raise ValueError('ანგარიშზე არასაკმარისი თანხაა')
            time.sleep(0.0001)
            self.balance = current - amount


# შემდეგ:

# 1. **Lock-ის გარეშე.** 10 thread-ს თითოეულმა ანგარიშზე 100-ჯერ შეიტანოს 10 ლარი. საწყისი ბალანსი იყოს 0. დაბეჭდეთ მოსალოდნელი და რეალური ბალანსი;
# 2. **Lock-ით.** `BankAccount`-ს დაუმატეთ `threading.Lock` (`self._lock`) და ორივე მეთოდში ბალანსის შეცვლა `with self._lock:` ბლოკში მოაქციეთ. გაიმეორეთ იგივე ტესტი;
# 3. **შეტანა და გატანა ერთდროულად.** 5 thread ანგარიშზე 100-ჯერ შეიტანოს 10 ლარი და 5 thread 100-ჯერ გაიტანოს 10 ლარი. საწყისი ბალანსი იყოს 5000, რომ გატანისას თანხა არ შემოაკლდეს. ბოლოს ბალანსი ისევ 5000 უნდა იყოს.

# **მაგალითი.**

# ```
# Lock-ის გარეშე: მოსალოდნელი 10000, მივიღეთ 1840
# Lock-ით:        მოსალოდნელი 10000, მივიღეთ 10000
# შეტანა + გატანა: საბოლოო ბალანსი 5000
# ```


def repeat(operation):
    for _ in range(100):
        operation(10)


def run_threads(operations):
    threads = [threading.Thread(target=repeat, args=(op,)) for op in operations]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()


def task2():
    unsafe = BankAccount(use_lock=False)
    run_threads([unsafe.deposit] * 10)
    print(f'Lock-ის გარეშე: მოსალოდნელი 10000, მივიღეთ {unsafe.balance}')

    safe = BankAccount()
    run_threads([safe.deposit] * 10)
    print(f'Lock-ით:        მოსალოდნელი 10000, მივიღეთ {safe.balance}')

    account = BankAccount(5000)
    run_threads([account.deposit] * 5 + [account.withdraw] * 5)
    print(f'შეტანა + გატანა: საბოლოო ბალანსი {account.balance}')


# ---

# ## 3. CPU ამოცანა: ერთი thread, რამდენიმე thread და რამდენიმე process

# ამ ამოცანაში დაინახავთ, რომ პროცესორზე დამოკიდებულ ამოცანას `threading` ვერ აჩქარებს, `multiprocessing` კი აჩქარებს.

# დაწერეთ ორი ფუნქცია:


def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def count_primes(start, end):
    return sum(1 for n in range(start, end) if is_prime(n))


# დიაპაზონი `[0, 2_000_000)` დაყავით ოთხ თანაბარ ნაწილად (`ranges = [(0, 500_000), (500_000, 1_000_000), ...]`) და თითოეული ნაწილისთვის გამოიძახეთ `count_primes`. შეასრულეთ სამი ვარიანტი და თითოეული გაზომეთ (`concurrent.futures`-ის ორივე executor-ს ერთნაირი ინტერფეისი აქვს):

# 1. **თანმიმდევრულად** (`for` ციკლით);
# 2. **`threading`-ით**: `ThreadPoolExecutor(max_workers=4)` და `executor.map`;
# 3. **`multiprocessing`-ით**: `ProcessPoolExecutor(max_workers=4)` და `executor.map`. რადგან `count_primes` ორ არგუმენტს იღებს, `executor.map`-ს გადაეცით ორი ცალკე სია: საწყისი და ბოლო მნიშვნელობები (`executor.map(count_primes, starts, ends)`). ეს ვარიანტი `if __name__ == '__main__':` ბლოკში ჩაწერეთ.

# სამივე ვარიანტმა ერთი და იგივე საერთო რაოდენობა უნდა დააბრუნოს. ეს რაოდენობა `[0, 2_000_000)`-ზე **148933** არის. ეს გამოიყენეთ საკუთარი ამოხსნის შესამოწმებლად.

# **მაგალითი.**

# ```
# ვარიანტი            დრო (წმ)   მარტივი რიცხვები
# თანმიმდევრული         3.62      148933
# Threads (4)            3.71      148933
# Processes (4)          1.05      148933
# ```


def task3():
    ranges = [(i, i + 500_000) for i in range(0, 2_000_000, 500_000)]
    starts = [start for start, _ in ranges]
    ends = [end for _, end in ranges]
    results = []

    begin = time.perf_counter()
    total = 0
    for start, end in ranges:
        total += count_primes(start, end)
    results.append(('თანმიმდევრული', time.perf_counter() - begin, total))

    for name, pool in (('Threads (4)', ThreadPoolExecutor),
                       ('Processes (4)', ProcessPoolExecutor)):
        begin = time.perf_counter()
        with pool(max_workers=4) as executor:
            total = sum(executor.map(count_primes, starts, ends))
        results.append((name, time.perf_counter() - begin, total))

    print(f"{'ვარიანტი':<20}{'დრო (წმ)':>8}   მარტივი რიცხვები")
    for name, seconds, total in results:
        print(f'{name:<20}{seconds:>8.2f}   {total}')


# task3 (multiprocessing) მხოლოდ ამ ბლოკიდან გამოიძახება
if __name__ == '__main__':
    task1()
    print()
    task2()
    print()
    task3()