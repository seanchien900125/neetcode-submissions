class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        for i in range(len(numbers)):

            tmp = target - numbers[i]

            r = len(numbers) - 1
            l = i + 1

            while  l <= r:

                mid = l + (r - l) // 2

                if tmp == numbers[mid]:
                    return [i+1, mid+1]
                elif numbers[mid] < tmp:
                    l = mid + 1
                else:
                    r = mid - 1
        return [] 