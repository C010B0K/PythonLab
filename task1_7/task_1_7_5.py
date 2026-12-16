def median(numbers):
    nums = sorted(numbers)

    n = len(nums)

    if n == 0:
        return None

    if n % 2 == 1:
        return nums[n // 2]
    else:
        return (nums[n // 2 - 1] + nums[n // 2]) / 2


numbers = [5, 2, 8, 1, 9]

print('Медиана:', median(numbers))
print('Исходный список:', numbers)