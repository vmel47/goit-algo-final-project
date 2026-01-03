import random
from collections import Counter
import matplotlib.pyplot as plt


def get_analytical_probabilities() -> dict[int, float]:
    counts = {
        2: 1,  3: 2,  4: 3,  5: 4,  6: 5,  7: 6,
        8: 5,  9: 4, 10: 3, 11: 2, 12: 1
    }
    total = 36
    return {s: c / total for s, c in counts.items()}


def simulate_dice_rolls(num_rolls: int) -> dict[int, float]:
    if num_rolls <= 0:
        raise ValueError("num_rolls має бути додатним числом.")

    counter = Counter()

    for _ in range(num_rolls):
        d1 = random.randint(1, 6)
        d2 = random.randint(1, 6)
        counter[d1 + d2] += 1

    return {s: counter.get(s, 0) / num_rolls for s in range(2, 13)}


def compare_probabilities(
    mc: dict[int, float],
    analytical: dict[int, float]
) -> dict[int, float]:
    # Обчислює абсолютну похибку між Monte-Carlo та аналітичними значеннями.
    return {s: abs(mc[s] - analytical[s]) for s in range(2, 13)}


def print_comparison_table(
    mc: dict[int, float],
    analytical: dict[int, float]
) -> None:
    # Виводить таблицю порівняння ймовірностей.
    errors = compare_probabilities(mc, analytical)

    header = f"{'Сума':>4} | {'P(MC)':>10} | {'P(аналіт.)':>10} | {'|Δ|':>10}"
    print(header)
    print("-" * len(header))

    for s in range(2, 13):
        print(
            f"{s:>4} | "
            f"{mc[s]:>10.6f} | "
            f"{analytical[s]:>10.6f} | "
            f"{errors[s]:>10.6f}"
        )

    print("\nПідсумок:")
    print(f"Середня абсолютна похибка (MAE): {sum(errors.values()) / len(errors):.6f}")
    print(f"Максимальна абсолютна похибка: {max(errors.values()):.6f}")


def plot_probabilities(
    mc: dict[int, float],
    analytical: dict[int, float],
    n: int
) -> None:
    sums = list(range(2, 13))
    mc_vals = [mc[s] for s in sums]
    anal_vals = [analytical[s] for s in sums]

    plt.figure()
    plt.bar(sums, mc_vals, tick_label=sums, label="Monte-Carlo")
    plt.scatter(sums, anal_vals, zorder=3, label="Аналітичні значення")

    plt.xlabel("Сума чисел на кубиках")
    plt.ylabel("Ймовірність")
    plt.title(f"Ймовірність сум (Метод Монте-Карло), N = {n}")
    plt.legend()

    for s, p in zip(sums, mc_vals):
        plt.text(s, p, f"{p * 100:.2f}%", ha="center", va="bottom")

    plt.show()


if __name__ == "__main__":
    random.seed(42)

    analytical = get_analytical_probabilities()

    for n in [100, 1_000, 10_000, 100_000]:
        print(f"\n=== Кількість симуляцій: {n} ===")
        mc_probs = simulate_dice_rolls(n)

        print_comparison_table(mc_probs, analytical)
        plot_probabilities(mc_probs, analytical, n)
