import time

COINS = [50, 25, 10, 5, 2, 1]

def find_coins_greedy(amount):

    result = {}
    for coin in COINS:
        if amount >= coin:
            count = amount // coin 
            if count > 0:
                result[coin] = count
                amount -= coin * count 
    return result

def find_min_coins(amount):

    dp = [float('inf')] * (amount + 1)
    dp[0] = 0
    
    used_coin = [0] * (amount + 1)

    for i in range(1, amount + 1):
        for coin in COINS:
            if i >= coin:
                if dp[i - coin] + 1 < dp[i]:
                    dp[i] = dp[i - coin] + 1
                    used_coin[i] = coin

    result = {}
    current_amount = amount
    while current_amount > 0:
        coin = used_coin[current_amount]
        if coin in result:
            result[coin] += 1
        else:
            result[coin] = 1
        current_amount -= coin

    return result

# --- Блок тестування ---
if __name__ == "__main__":
    test_amount = 113
    print(f"Сума: {test_amount}")
    print("Жадібний алгоритм:", find_coins_greedy(test_amount))
    print("Динамічне програмування:", find_min_coins(test_amount))
    print("-" * 20)

    # Тест на великій сумі
    large_amount = 10000 
    
    start_time = time.time()
    find_coins_greedy(large_amount)
    greedy_time = time.time() - start_time
    
    start_time = time.time()
    find_min_coins(large_amount)
    dp_time = time.time() - start_time

    print(f"Час виконання для суми {large_amount}:")
    print(f"Greedy: {greedy_time:.6f} сек")
    print(f"Dynamic Programming: {dp_time:.6f} сек")