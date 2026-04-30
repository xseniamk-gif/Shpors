def find_max_substring_length(s):
    # Шаг 1: найти все позиции, где начинается QQ или больше
    boundaries = []
    i = 0
    while i < len(s):
        if s[i:i + 2] == "QQ":
            start = i
            # Ищем конец группы Q
            while i < len(s) and s[i] == "Q":
                i += 1
            boundaries.append((start, i - 1))  # (начало, конец) группы
        else:
            i += 1

    # Шаг 2: перебираем пары соседних границ
    max_len = 0
    for j in range(len(boundaries) - 1):
        # Конец первой границы + 1
        start = boundaries[j][1] + 1
        # Начало второй границы - 1
        end = boundaries[j + 1][0] - 1

        if start <= end:
            substring = s[start:end + 1]
            # Проверяем, нет ли внутри QQ
            if "QQ" not in substring:
                max_len = max(max_len, len(substring))

    return max_len


# Чтение из файла
with open("data.txt", "r") as f:
    s = f.read().strip()

result = find_max_substring_length(s)
print(result)