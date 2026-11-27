def linear_search(nums, x):
    """Индекс первого вхождения x или -1. O(n)."""
    for i, v in enumerate(nums):
        if v == x:
            return i
    return -1


def binary_search(sorted_nums, x):
    """Индекс любого вхождения x в списке, отсортированном по возрастанию, или -1.
    На неотсортированном списке результат не определён. O(log n).
    """
    lo, hi = 0, len(sorted_nums) - 1
    while lo <= hi:                      
        mid = (lo + hi) // 2
        if sorted_nums[mid] == x:
            return mid
        if sorted_nums[mid] < x:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


def two_sum_brute(nums, target):
    """Пара (i, j), i < j, nums[i] + nums[j] == target, или None. O(n^2)."""
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            if nums[i] + nums[j] == target:
                return (i, j)
    return None


def two_sum_fast(nums, target):
    """То же, но за один проход со словарём. O(n)."""
    seen = {}                            
    for j, v in enumerate(nums):
        need = target - v
        if need in seen:
            return (seen[need], j)       
        seen[v] = j
    return None