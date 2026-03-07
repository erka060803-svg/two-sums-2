twosum.py

nums = [4, 6, 3, 8]
target = 10

for i in range(len(nums));
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
            print([i, j])






nums = [4, 6, 3, 8]
target = 10
complement = {}
for i, num in enumerate(nums): # a dictionary 
  complement[num]=i
for i, num in enumerate(nums):
  num2 in target-num
  if num2 in complement:
    j = complement[num2]
    if i < j:
      print([i, j])
