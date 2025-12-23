
nums = list(map(int, input().split()))

k = int(input())

low = 0
high = len(nums) - 1
index = -1

while low <= high:
    mid = (low + high) // 2

    if nums[mid] == k:
        index = mid
        break

   
    if nums[low] <= nums[mid]:
        if nums[low] <= k < nums[mid]:
            high = mid - 1
        else:
            low = mid + 1
  
    else:
        if nums[mid] < k <= nums[high]:
            low = mid + 1
        else:
            high = mid - 1


print(index)
