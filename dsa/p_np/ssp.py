from functools import cache

def subset_sum(nums: list[int], target: int) -> bool:
    # cached version
    # O(n * targert)
    @cache
    def find_subset_sum(index: int, remaining: int) -> bool:
        if remaining == 0:
            return True
        if index < 0:
            return False
        if nums[index] > remaining:
            return find_subset_sum(index - 1, remaining)
        else:
            skip_current = find_subset_sum(index - 1, remaining)
            choose_current = find_subset_sum(index - 1, remaining - nums[index])
            return skip_current or choose_current

    return find_subset_sum(len(nums) - 1, target)

# BigO (2 ^ n)
# def find_subset_sum(nums: list[int], target: int, index: int) -> bool:
#     if target == 0:
#         return True
#     if index < 0 and target != 0:
#         return False
#     if nums[index] > target:
#         return find_subset_sum(nums, target, index - 1)
#     else:
#         skip_current = find_subset_sum(nums, target, index - 1)
#         choose_current = find_subset_sum(nums, target - nums[index], index - 1)
#     return skip_current or choose_current
