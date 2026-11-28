def quick_sort(nums):

    if len(nums) <= 1:
        return nums
    
    pivot = nums[-1]
    less = []
    equal = []
    greater = []

    for num in nums:
        if num < pivot:
            less.append(num)
        elif num == pivot:
            equal.append(num)
        elif num > pivot:
            greater.append(num)
        
    return quick_sort(less) + equal + quick_sort(greater)
