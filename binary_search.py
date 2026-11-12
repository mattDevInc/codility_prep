import time

def search (nums: list[int], target : int ) -> int :
    left = 0
    right = len(nums) - 1

    while left <= right :
        split = (right + left) // 2

        if target == nums[split] :
            return split
        elif target < nums[split] :
            right = split - 1
        else :
            left = split + 1

    return - 1

print(search([-1,0,3,5,9,12], 9))