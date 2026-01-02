import timeit

def find_coins_greedy(amount):
    coins = [50, 25, 10, 5, 2, 1]
    result = {}
    for coin in coins:
        if amount >= coin:
            count = amount // coin
            amount %= coin
            result[coin] = count
    return result

def find_min_coins(amount):
    coins = [1, 2, 5, 10, 25, 50]
    min_coins_count = [0] + [float('inf')] * amount
    last_coin_used = [0] * (amount + 1)
    for i in range(1, amount + 1):
        for coin in coins:
            if i >= coin and min_coins_count[i - coin] + 1 < min_coins_count[i]:
                min_coins_count[i] = min_coins_count[i - coin] + 1
                last_coin_used[i] = coin
    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = last_coin_used[current_amount]
        result[coin] = result.get(coin, 0) + 1
        current_amount -= coin
    return result

test_amounts = [113, 2418, 5653]

for amt in test_amounts:
    print(f"--- СУМА: {amt} ---")
    
    greedy_res = find_coins_greedy(amt)
    dp_res = find_min_coins(amt)
    
    print(f"Жадібний (результат):  {greedy_res}")
    print(f"Динамічний (результат): {dp_res}")
    
    greedy_time = timeit.timeit(lambda: find_coins_greedy(amt), number=100)
    dp_time = timeit.timeit(lambda: find_min_coins(amt), number=100)
    
    print(f"Час жадібного (100 ітерацій):  {greedy_time:.6f} сек")
    print(f"Час динамічного (100 ітерацій): {dp_time:.6f} сек")
    print("\n")