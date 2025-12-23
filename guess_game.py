def ask_n():
    while True:
        try:
            n = int(input("Введіть n (верхня межа, ціле число >= 1): "))
            if n >= 1:
                return n
            print("❌ n має бути >= 1.")
        except ValueError:
            print("❌ Введіть ціле число.")

def ask_answer(guess):
    """
    Повертає:
    'eq'  - якщо вгадав
    'lt'  - якщо загадане менше за guess
    'gt'  - якщо загадане більше за guess
    """
    while True:
        ans = input(
            f"Я думаю, це {guess}. Відповідь: (=) вгадав / (<) менше / (>) більше: "
        ).strip().lower()

        if ans in ["=", "==", "в", "вгадав", "так", "y", "yes"]:
            return "eq"
        if ans in ["<", "менше", "m", "less"]:
            return "lt"
        if ans in [">", "більше", "б", "more"]:
            return "gt"

        print("❌ Невірна відповідь. Введіть '=', '<' або '>'.")

def game():
    print("🎮 Гра: Ви загадуєте число, а комп'ютер вгадує методом ділення навпіл.")
    n = ask_n()
    print(f"\nЗагадайте ціле число від 1 до {n}. Я починаю вгадувати!\n")

    left, right = 1, n
    steps = 0

    while left <= right:
        steps += 1
        mid = (left + right) // 2

        print(f"Крок {steps}: поточний відрізок [{left}; {right}] -> припущення {mid}")
        res = ask_answer(mid)

        if res == "eq":
            print(f"\n✅ Я вгадав число {mid} за {steps} ход(и/ів)!")
            return

        elif res == "gt":
            left = mid + 1

        elif res == "lt":
            right = mid - 1

        # Якщо відповіді суперечливі (наприклад, людина помиляється)
        if left > right:
            print("\n⚠️ Вийшло протиріччя у відповідях.")
            print("Можливо, ви випадково відповіли неправильно. Спробуйте зіграти ще раз.")
            return

if __name__ == "__main__":
    game()
