### Лабораторная работа 7

#### search.py

```python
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
```


#### sorting.py

```python
def bubble_sort(nums):
    """Новый отсортированный список, исходный не меняется."""
    a = nums[:]
    n = len(a)
    for p in range(n - 1):
        swapped = False
        for i in range(n - 1 - p):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:                
            break
    return a


def insertion_sort(nums):
    """Тот же контракт, что у bubble_sort."""
    a = nums[:]
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a


def selection_sort(nums):
    """Тот же контракт, что у bubble_sort."""
    a = nums[:]
    n = len(a)
    for i in range(n - 1):
        m = i
        for j in range(i + 1, n):
            if a[j] < a[m]:
                m = j
        a[i], a[m] = a[m], a[i]
    return a
```



#### check.py

```python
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
```


#### bench.py

```python
import os
import random
import timeit
from src.lab04.io_txt_csv import write_csv   
from src.lab07.search import linear_search, binary_search, two_sum_brute, two_sum_fast
from src.lab07.sorting import bubble_sort, insertion_sort, selection_sort

QUADRATIC_LIMIT = 10_000   


def t(fn):
    return min(timeit.repeat(fn, number=1, repeat=3))


def bench_sorts(n, rows):
    data = [random.randint(-10**6, 10**6) for _ in range(n)]
    impls = {"sorted": sorted, "bubble": bubble_sort,
             "insertion": insertion_sort, "selection": selection_sort}
    for name, fn in impls.items():
        if name != "sorted" and n > QUADRATIC_LIMIT:
            rows.append(["sort", n, name, "skipped"])
            continue
        rows.append(["sort", n, name, t(lambda: fn(data))])


def bench_search(rows, n=100_000, q=10_000):
    data = [random.randint(-10**6, 10**6) for _ in range(n)]
    queries = [random.randint(-10**6, 10**6) for _ in range(q)]
    t_sort = t(lambda: sorted(data))
    s = sorted(data)
    rows.append(["search", n, "linear", timeit.timeit(
        lambda: [linear_search(data, x) for x in queries], number=1)])
    t_bin = t(lambda: [binary_search(s, x) for x in queries])
    rows.append(["search", n, "binary (запросы)", t_bin])
    rows.append(["search", n, "sort + binary", t_sort + t_bin]) 


def bench_two_sum(n, rows):
    nums = [random.randint(-10**6, 10**6) for _ in range(n)]
    i, j = random.sample(range(n), 2)
    target = nums[i] + nums[j]                  
    rows.append(["two_sum", n, "brute", t(lambda: two_sum_brute(nums, target))])
    rows.append(["two_sum", n, "fast", t(lambda: two_sum_fast(nums, target))])


def main():
    random.seed(42)
    rows = []
    for n in (1_000, 10_000, 100_000):
        bench_sorts(n, rows)
    bench_search(rows)
    for n in (1_000, 10_000):
        bench_two_sum(n, rows)

    print(f"{'task':<9}{'n':>9}  {'impl':<18}{'seconds':>12}")
    for task, n, impl, sec in rows:
        s = sec if isinstance(sec, str) else f"{sec:.6f}"
        print(f"{task:<9}{n:>9}  {impl:<18}{s:>12}")

    os.makedirs("data/lab07", exist_ok=True)
    write_csv([("task", "n", "impl", "seconds")] + rows, "data/lab07/bench.csv")


if __name__ == "__main__":
    main()
```

![](../../images/lab07/01.png)
![](../../images/lab07/02.png)
![](../../images/lab07/03.png)