def insertion_sort(nums: list[int]) -> list[int]:
    if len(nums) < 2:
        return nums
    for i in range(1, len(nums)):
        j = i
        while j > 0:
            if nums[j - 1] > nums[j]:
                nums[j], nums[j - 1] = nums[j - 1], nums[j]
            j -= 1
    return nums

# BigO (n^2); but for already sorted array it's O(n)

"""
Justifications for insertion sort:

Fast: for very small data sets (even faster than merge sort and quicksort, which we'll cover later)

Adaptive: Faster for partially sorted data sets

Stable: Does not change the relative order of elements with equal keys

In-Place: Only requires a constant amount of memory

Online: Can sort a list as it receives it

Many production sorting implementations use insertion sort for very small inputs under a certain threshold (very small, like 10-ish), and switch to something like quicksort for larger inputs. They use insertion sort because:

    There is no recursion overhead

    It has a tiny memory footprint

    It's a stable sort as described above


"""