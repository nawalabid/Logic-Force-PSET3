def suspicious_device_detection(nums):
    n=len(nums)
    identifiers=[nums[0],nums[n//2],nums[-1]]

    for i in identifiers:
        count = 0

        for j in nums:
            if j==i:
                count+=1
            elif count>(n//2):
                break

        if count==(n//2):
            return i

    return None

nums = [2,1,2,5,3,2]
print("Array with distinct identifiers:",nums)
answer=suspicious_device_detection(nums)
print("Identifier:",answer)


