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