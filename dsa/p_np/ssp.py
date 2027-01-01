def subset_sum(nums: list[int], target: int) -> bool:
    return find_subset_sum(nums, target, len(nums) - 1)

# BigO (2 ^ n)
def find_subset_sum(nums: list[int], target: int, index: int) -> bool:
    if target == 0:
        return True
    if index < 0 and target != 0:
        return False
    if nums[index] > target:
        return find_subset_sum(nums, target, index - 1)
    else:
        skip_current = find_subset_sum(nums, target, index - 1)
        choose_current = find_subset_sum(nums, target - nums[index], index - 1)
    return skip_current or choose_current