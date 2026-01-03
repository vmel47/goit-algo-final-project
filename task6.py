
items = {
    "pizza": {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog": {"cost": 30, "calories": 200},
    "pepsi": {"cost": 10, "calories": 100},
    "cola": {"cost": 15, "calories": 220},
    "potato": {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: dict, budget: int):
    total_calories = 0
    remaining_budget = budget
    chosen_items = []

    # Формуємо список (назва, cost, calories, ratio) і сортуємо за ratio
    ranked = []
    for name, info in items.items():
        cost = info["cost"]
        calories = info["calories"]
        ratio = calories / cost
        ranked.append((name, cost, calories, ratio))

    ranked.sort(key=lambda x: x[3], reverse=True)

    # Вибираємо страви в порядку найкращого ratio
    for name, cost, calories, _ in ranked:
        if cost <= remaining_budget:
            chosen_items.append(name)
            remaining_budget -= cost
            total_calories += calories

    spent_budget = budget - remaining_budget
    return total_calories, spent_budget, chosen_items


def dynamic_programming(items: dict, budget: int):
    names = list(items.keys())
    n = len(names)

    # dp[i][b] — макс. калорійність, використовуючи перші i страв при бюджеті b
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    # Заповнення таблиці
    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        calories = items[name]["calories"]

        for b in range(budget + 1):
            # Не беремо поточну страву
            dp[i][b] = dp[i - 1][b]

            # Беремо поточну страву, якщо влазить у бюджет
            if cost <= b:
                candidate = dp[i - 1][b - cost] + calories
                if candidate > dp[i][b]:
                    dp[i][b] = candidate

    # Відновлення вибраних страв (backtracking)
    chosen_items = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            chosen_items.append(name)
            b -= items[name]["cost"]

    chosen_items.reverse()
    spent_budget = budget - b
    return dp[n][budget], spent_budget, chosen_items


if __name__ == "__main__":
    budget = 100

    greedy_result = greedy_algorithm(items, budget)
    dp_result = dynamic_programming(items, budget)

    print("Greedy:", greedy_result)
    print("DP:", dp_result)
