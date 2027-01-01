 
# - `aiohttp` უნდა იყოს დაყენებული (`pip install aiohttp`).
# - ქსელური ამოცანებისთვის გამოიყენეთ საჯარო API `https://jsonplaceholder.typicode.com/posts/{id}`.
# - ყველა HTTP მოთხოვნას დაამატეთ `aiohttp.ClientTimeout(total=10)` და `response.raise_for_status()`.
# - ყველა პროგრამის შესასვლელი წერტილი იყოს `asyncio.run(main())` `if __name__ == '__main__':` ბლოკში.
 
# ---
 
import asyncio
import time
 
import aiohttp
 
# ## 1. `await`, `create_task` და `gather`: სამი მიდგომის შედარება
 
# დაწერეთ კორუტინა `download(name, seconds)`, რომელიც:
# - ბეჭდავს `{name} START`;
# - `asyncio.sleep(seconds)`-ით ელოდება მითითებულ დროს (ფაილის ჩამოტვირთვის იმიტაცია);
# - ბეჭდავს `{name} DONE`;
# - აბრუნებს სტრიქონს `'{name} done'`.
 
 
async def download(name, seconds):
    print(f'{name} START')
    await asyncio.sleep(seconds)
    print(f'{name} DONE')
    return f'{name} done'
 
 
# სამი ფაილი გამოიყენეთ ამ მონაცემებით: `('file_a', 3)`, `('file_b', 1)`, `('file_c', 2)`. დაწერეთ სამი ცალკე კორუტინა, თითოეული ერთსა და იმავე სამ ჩამოტვირთვას სხვადასხვა გზით ასრულებს და ბოლოს ბეჭდავს ჯამურ დროსა და შედეგებს:
 
# 1. **`await`-ით, სათითაოდ:** `await download(...)` სამჯერ ზედიზედ;
 
 
async def run_sequential():
    print('--- await, სათითაოდ ---')
    start = time.perf_counter()
    results = [
        await download('file_a', 3),
        await download('file_b', 1),
        await download('file_c', 2),
    ]
    seconds = time.perf_counter() - start
    print(results)
    print(f'დრო: {seconds:.2f} წმ\n')
    return seconds
 
 
# 2. **`create_task`-ით:** სამივე კორუტინა შექმენით `asyncio.create_task`-ით და შემდეგ **თითოეულს ცალ-ცალკე** დაელოდეთ (`await task_a`, `await task_b`, `await task_c`);
 
 
async def run_create_task():
    print('--- create_task ---')
    start = time.perf_counter()
    task_a = asyncio.create_task(download('file_a', 3))
    task_b = asyncio.create_task(download('file_b', 1))
    task_c = asyncio.create_task(download('file_c', 2))
    results = [await task_a, await task_b, await task_c]
    seconds = time.perf_counter() - start
    print(results)
    print(f'დრო: {seconds:.2f} წმ\n')
    return seconds
 
 
# 3. **`gather`-ით:** `asyncio.gather(...)`.
 
 
async def run_gather():
    print('--- gather ---')
    start = time.perf_counter()
    results = await asyncio.gather(
        download('file_a', 3),
        download('file_b', 1),
        download('file_c', 2),
    )
    seconds = time.perf_counter() - start
    print(results)
    print(f'დრო: {seconds:.2f} წმ\n')
    return seconds
 
  
def print_table(rows):
    print(f"{'ვარიანტი':<20}{'დრო (წმ)':>8}")
    for name, seconds in rows:
        print(f'{name:<20}{seconds:>8.2f}')
 
 
async def task1():
    print_table([
        ('await, სათითაოდ', await run_sequential()),
        ('create_task', await run_create_task()),
        ('gather', await run_gather()),
    ])
 
 
# ---
 
# ## 2. შეცდომების დამუშავება: `gather` და `return_exceptions`
 
# დაწერეთ კორუტინა `parse_age(value)`, რომელიც:
# - `asyncio.sleep(0.5)`-ით ელოდება;
# - თუ `value` რიცხვი არ არის (`value.isdigit()` აბრუნებს `False`-ს), იწვევს `ValueError(f"'{value}' არ არის რიცხვი")`;
# - წინააღმდეგ შემთხვევაში აბრუნებს `int(value)`-ს.
 
 
async def parse_age(value):
    await asyncio.sleep(0.5)
    if not value.isdigit():
        raise ValueError(f"'{value}' არ არის რიცხვი")
    return int(value)
 
 
# გამოიყენეთ მონაცემები: `values = ['25', 'abc', '31', '-', '40']`. შემდეგ:
 
# 1. **`return_exceptions` გარეშე.** გაუშვით ყველა მნიშვნელობისთვის `asyncio.gather`-ით და მოაქციეთ `try/except ValueError`-ში. დაბეჭდეთ, რომელი შეცდომა დაიჭირეთ. ამ ვარიანტში წარმატებული მნიშვნელობების შედეგები ხელთ აღარ გვრჩება;
# 2. **`return_exceptions=True`-ით.** გაუშვით იგივე და `results` სია გადაიარეთ. ყოველი ელემენტისთვის `isinstance(result, Exception)`-ით გაარჩიეთ, შეცდომაა თუ ჩვეულებრივი მნიშვნელობა. დაბეჭდეთ ცალკე წარმატებული შედეგები და ცალკე შეცდომების რაოდენობა;
# 3. **ინდექსებით.** `results` სიის რიგი `values` სიის რიგს ემთხვევა. ამ ფაქტის გამოყენებით დაბეჭდეთ, **რომელი მნიშვნელობა** ჩავარდა (მაგ. `'abc' -> ValueError`).
  
 
async def task2():
    values = ['25', 'abc', '31', '-', '40']
 
    # 1
    try:
        await asyncio.gather(*(parse_age(value) for value in values))
    except ValueError as error:
        print(f'gather (return_exceptions=False): დაიჭირა ValueError: {error}')
 
    # 2
    results = await asyncio.gather(*(parse_age(value) for value in values),
                                   return_exceptions=True)
    successful = [r for r in results if not isinstance(r, Exception)]
    print(f'\nშედეგები: {results}')
    print(f'წარმატებული: {successful}')
    print(f'შეცდომების რაოდენობა: {len(results) - len(successful)}')
 
    # 3
    print('\nჩავარდნილი მნიშვნელობები:')
    for value, result in zip(values, results):
        if isinstance(result, Exception):
            print(f'{value!r} -> {type(result).__name__}')
 
  
# ## 3. `aiohttp`: თანმიმდევრული და ერთდროული მოთხოვნები
 
# დაწერეთ კორუტინა `fetch_post(session, post_id)`, რომელიც `https://jsonplaceholder.typicode.com/posts/{post_id}` მისამართზე აგზავნის `GET` მოთხოვნას (ლექციის `fetch` ფუნქციის მსგავსად) და აბრუნებს პოსტის `title`-ს.
 
POSTS_URL = 'https://jsonplaceholder.typicode.com/posts'
 
 
async def fetch_post(session, post_id):
    timeout = aiohttp.ClientTimeout(total=10)
    async with session.get(f'{POSTS_URL}/{post_id}', timeout=timeout) as response:
        response.raise_for_status()
        data = await response.json()
        return data['title']
 
 
# გაზომეთ `id`-ები 1-დან 50-ის ჩათვლით ორი ვარიანტით. ორივე ვარიანტში გამოიყენეთ **ერთი საერთო** `aiohttp.ClientSession`:
 
# 1. **თანმიმდევრულად:** `for` ციკლი, რომელშიც ყოველ მოთხოვნას `await`-ით ელოდებით;
# 2. **ერთდროულად:** `asyncio.gather(*(...))`.
 
# დარწმუნდით, რომ ორივე ვარიანტმა ერთი და იმავე სია დააბრუნა.
 
# **მეორე ნაწილი: ჩავარდნილი მოთხოვნები.** დაამატეთ ორი არარსებული `id`: `9999` და `10000` (სერვერი მათზე `404`-ს აბრუნებს). გაუშვით მოთხოვნები 52 `id`-ზე `gather`-ით `return_exceptions=True`-ით, შეცდომები ცალკე გაფილტრეთ და დაბეჭდეთ, რომელი `id`-ები ჩავარდა და რა შეცდომით (`aiohttp.ClientResponseError`-ს აქვს ატრიბუტი `status`).
  
async def task3():
    post_ids = list(range(1, 51))
 
    async with aiohttp.ClientSession() as session:
        start = time.perf_counter()
        sequential = []
        for post_id in post_ids:
            sequential.append(await fetch_post(session, post_id))
        sequential_time = time.perf_counter() - start
 
        start = time.perf_counter()
        concurrent = await asyncio.gather(
            *(fetch_post(session, post_id) for post_id in post_ids))
        gather_time = time.perf_counter() - start
 
        assert sequential == concurrent, 'სიები არ ემთხვევა'
        print_table([('თანმიმდევრული', sequential_time),
                     ('gather', gather_time)])
 
        # მეორე ნაწილი
        all_ids = post_ids + [9999, 10000]
        results = await asyncio.gather(
            *(fetch_post(session, post_id) for post_id in all_ids),
            return_exceptions=True)
 
    failed = [(post_id, result) for post_id, result in zip(all_ids, results)
              if isinstance(result, Exception)]
    print(f'\nწარმატებული: {len(results) - len(failed)}')
    print(f'ჩავარდა: {len(failed)}')
    for post_id, error in failed:
        if isinstance(error, aiohttp.ClientResponseError):
            print(f'post {post_id} -> {error.status}')
        else:
            print(f'post {post_id} -> {type(error).__name__}')
 
 
async def main():
    await task1()
    print()
    await task2()
    print()
    await task3()
 
 
if __name__ == '__main__':
    asyncio.run(main())