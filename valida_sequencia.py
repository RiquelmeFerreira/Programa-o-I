def valida_seq(nums):
    for i in range(len(nums)):
        if nums[i] % 2 != 0 and (i+1) % 2 == 0:
            pos = i
            return pos
        elif nums[i] % 3 != 0 and (i+1) % 3 == 0:
            pos = i
            return pos
            
print(valida_seq([11, 8, 9, 4, 11, 6]))
print(valida_seq([11, 8, 9, 4, 11, 10]))
print(valida_seq([1, 2, 2, 4, 5, 6]))