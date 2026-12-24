def quick_sort(nums: list[int], low: int, high: int) -> None:
    if low < high:
        mid = partition(nums, low, high)
        quick_sort(nums, low, mid - 1)
        quick_sort(nums, mid + 1, high)


def partition(nums: list[int], low: int, high: int) -> int:
    pivot = nums[high] # Set pivot to the element at index high
    i = low - 1
    for j in range(low, high):
        if nums[j] < pivot:
            i += 1
            nums[i], nums[j] = nums[j], nums[i]
    nums[i + 1], nums[high] = nums[high], nums[i + 1]
    return i + 1

# BigO (n^2) with already sorted list; avg case is O(nlogn)

"""
Ways to ensure O(nlogn) performance

1. shuffle the list using random.shuffle(input_list)

2. Median of Three approach:
    Three elements (for example: the first, middle, and last elements) of each partition are chosen and the median is found between them. That item is then used as the pivot.
    it doesn't require randomness and impurity.

    
Why Use Quicksort?

Pros:

    Very fast: At least it is in the average case

    In-Place: Saves on memory, doesn't need to do a lot of copying and allocating

Cons:

    Typically unstable: changes the relative order of elements with equal keys

    Recursive: can incur a performance penalty in some implementations

    Pivot sensitivity: if the pivot is poorly chosen, it can lead to poor performance

All this said, quicksort is widely used in the real world because the trade-offs are often worth it. For example, it's a default in PostgreSQL, a popular open-source database.

I'd also like to shoutout Timsort, a hybrid of merge sort and insertion sort that was Python's default from version 2.3 to 3.10.
"""