import random
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort


def rand_list(lo_len=0, hi_len=50):
    return [random.randint(-100, 100) for _ in range(random.randint(lo_len, hi_len))]


def check_sorting(fn, trials=100):
    for _ in range(trials):
        nums = rand_list()
        copy = nums[:]
        assert fn(nums) == sorted(copy), f"{fn.__name__} ошиблась на {copy}"
        assert nums == copy, f"{fn.__name__} изменила исходный список {copy}"
    return trials


def check_search(trials=100):
    for _ in range(trials):
        nums = rand_list()
        x = random.randint(-100, 100)
        try:
            expected = nums.index(x)
        except ValueError:
            expected = -1
        assert linear_search(nums, x) == expected, f"linear: {nums}, x={x}"
        s = sorted(nums)
        queries = [x, 1000, -1000] + ([s[0], s[-1]] if s else [])
        for q in queries:
            i = binary_search(s, q)
            if q in s:
                assert i != -1 and s[i] == q, f"binary: {s}, x={q}"
            else:
                assert i == -1, f"binary: {s}, x={q}"
    return trials * 2


def check_two_sum(trials=100):
    for _ in range(trials):
        nums = rand_list()
        target = random.randint(-200, 200)
        a = two_sum_brute(nums, target)
        b = two_sum_fast(nums, target)
        assert (a is None) == (b is None), f"расхождение None: {nums}, {target}"
        for r in (a, b):
            if r is not None:
                i, j = r
                assert i < j and nums[i] + nums[j] == target, f"{nums}, {target}, {r}"
    return trials


if __name__ == "__main__":
    random.seed(42)
    total = 0
    for f in (bubble_sort, insertion_sort, selection_sort):
        total += check_sorting(f)
    total += check_search()
    total += check_two_sum()
    print(f"OK: {total} проверок")