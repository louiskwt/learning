def selection_sort(nums: list[int]) -> list[int]:
    nums_len = len(nums)
    for i in range(nums_len):
        smallest_idx = i
        
        for j in range(i + 1, nums_len):
            if nums[j] < nums[smallest_idx]:
                smallest_idx = j
        
        if smallest_idx != i:
            nums[i], nums[smallest_idx] = nums[smallest_idx], nums[i]
    
    return nums