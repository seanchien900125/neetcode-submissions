class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        '''
        temperatures [ 30, 38, 30, 36, 35, 40, 28 ]

        '''
        # results [ 1, 4, 1, 2, 1, 0, 0]
        results = [0] * len(temperatures)

        n = len(temperatures)

        for i in range(n-2, -1, -1):

            j = i + 1
            while j < n and temperatures[j] <= temperatures[i]:
               
                if results[j] == 0:
                    j = n
                    break
                j += results[j]

            if j < n: 
                results[i] = j - i

        return results