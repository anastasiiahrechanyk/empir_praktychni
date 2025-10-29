import math

RESULT_MESSAGES = {
    1: "Дужковий вираз правильний",
    2: "Зайвих правих дужок більше, ніж лівих",
    3: "Зайвих лівих дужок більше, ніж правих (незакриті відкриті дужки)",
    4: "Несумісні типи дужок (невідповідність типу закриття)"
}

#Синтаксичний аналізатор
def analyze_bracket_expression(expr):
    BRACKETS = {'(': ')', '[': ']', '{': '}'}
    OPENING = set(BRACKETS.keys())
    CLOSING = set(BRACKETS.values())

    stack = []
    for ch in expr:
        if ch in OPENING:
            stack.append(ch)
        elif ch in CLOSING:
            if not stack:
                return 2, RESULT_MESSAGES[2]
            last_open = stack.pop()
            if BRACKETS[last_open] != ch:
                return 4, RESULT_MESSAGES[4]
    if stack:
        return 3, RESULT_MESSAGES[3]
    return 1, RESULT_MESSAGES[1]

expressions = [
    "()", "(())", "([]){}", "{[()]}",  # правильні
    ")( ",  # зайвих правих
    "(()",  # зайвих лівих
    "[)",    # невідповідність типів
    "([)]",  # невідповідність типів
    "{([])}", "a*(b+c)", "[[[]]]",  # правильні
    "}", "(((", "]"  # неправильні
]

results = []
print("Результат")
for expr in expressions:
    code, message = analyze_bracket_expression(expr)
    results.append(code)
    print(f"{expr:<10} → Код {code}: {message}")

#Частоти ni
freq = {k: 0 for k in RESULT_MESSAGES.keys()}
for code in results:
    freq[code] += 1

N = sum(freq.values())
mean = sum(code * ni for code, ni in freq.items()) / N
variance = sum(((code - mean) ** 2) * ni for code, ni in freq.items()) / N
std = math.sqrt(variance)

nearest_code = min(RESULT_MESSAGES.keys(), key=lambda c: abs(c - mean))


#Виведення таблиць результатів
print("\n=== Таблиця результатів аналізу ===")
print(f"{'Код':<5}{'Результат аналізу':<70}{'Частота (ni)'}")
for code in sorted(freq.keys()):
    print(f"{code:<5}{RESULT_MESSAGES[code]:<70}{freq[code]}")

print("\n=== Статистичний аналіз ===")
print(f"Середнє значення: {mean:.6f}")
print(f"Дисперсія: {variance:.6f}")
print(f"Середньоквадратичне відхилення: {std:.6f}")
print(f"Найближчий код: {nearest_code} → {RESULT_MESSAGES[nearest_code]}")

