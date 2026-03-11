#!/usr/bin/env python3
"""Flash sort — distribution-based O(n) sort for uniform data."""
import sys, random
def flash_sort(arr):
    n = len(arr)
    if n <= 1: return arr
    m = max(1, n // 5)
    mn, mx = min(arr), max(arr)
    if mn == mx: return arr
    L = [0] * m
    c = (m - 1) / (mx - mn)
    for x in arr: L[int(c * (x - mn))] += 1
    for i in range(1, m): L[i] += L[i-1]
    # Permutation
    move = 0; j = 0; k = m - 1
    while move < n - 1:
        while j >= L[k]:
            j += 1; k = int(c * (arr[j] - mn))
        flash = arr[j]
        while j != L[k]:
            k = int(c * (flash - mn))
            L[k] -= 1
            arr[L[k]], flash = flash, arr[L[k]]
            move += 1
    # Insertion sort cleanup
    for i in range(1, n):
        key = arr[i]; j = i - 1
        while j >= 0 and arr[j] > key: arr[j+1] = arr[j]; j -= 1
        arr[j+1] = key
    return arr
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    arr = [random.randint(0, 1000) for _ in range(n)]
    result = flash_sort(arr)
    print(f"Sorted {n} items: {result[:15]}")
