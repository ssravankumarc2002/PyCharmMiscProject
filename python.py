nums = [1,2,4,5,8]
target = 9


def twosum(nums, target):
    """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
    lst = []
    for i in range(len(nums) - 1):
        if nums[i] + nums[i + 1] == target:
            lst.append(nums.index(nums[i]))
            lst.append(nums.index(nums[i + 1]))
        else:
            continue
    return lst
twosum(nums, target)
print(twosum(nums, target))

