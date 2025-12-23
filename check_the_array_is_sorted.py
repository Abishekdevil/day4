
nums = list(map(int, input().split()))


is_sorted = True

for i in range(len(nums) - 1):
    if nums[i] > nums[i + 1]:
        is_sorted = False
        break


print(is_sorted)
