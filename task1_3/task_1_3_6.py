def longest_increasing_subsequence(seq: list) -> list:
    """
    Находит самую продолжительную возрастающую последовательность
    (не обязательно непрерывную, но идущую по порядку в списке).
    """
    if not seq:
        return []

    # dp[i] - длина наибольшей возрастающей подпоследовательности, заканчивающейся на seq[i]
    dp = [1] * len(seq)
    # prev[i] - индекс предыдущего элемента в последовательности
    prev = [-1] * len(seq)

    for i in range(1, len(seq)):
        for j in range(i):
            if seq[j] < seq[i] and dp[j] + 1 > dp[i]:
                dp[i] = dp[j] + 1
                prev[i] = j

    # Находим индекс конца самой длинной последовательности
    max_len_idx = 0
    for i in range(len(seq)):
        if dp[i] > dp[max_len_idx]:
            max_len_idx = i

    # Восстанавливаем последовательность
    result = []
    current = max_len_idx
    while current != -1:
        result.append(seq[current])
        current = prev[current]

    result.reverse()
    return result

if __name__ == "__main__":
    l = [1, 0, 5, 3, 2, 3, 4, 5, 6, 12, 1, 2, 3, 5, 6, 3, 12, 18, 20]
    seq = longest_increasing_subsequence(l)
    print(f"Исходный список: {l}")
    print(f"Самая длинная возрастающая последовательность: {seq}")
    print(f"Её длина: {len(seq)}")