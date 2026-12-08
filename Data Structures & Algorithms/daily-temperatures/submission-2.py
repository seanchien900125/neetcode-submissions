class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        '''
        temperatures [ 30, 38, 30, 36, 35, 40, 28 ]

        '''
        # results [ 1, 4, 1, 2, 1, 0, 0]
        results = [0] * len(temperatures)

        # stack = [(5, 40), (6, 28) ]
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][1]:
                prev_id, prev_temp = stack.pop()
                results[prev_id] = i - prev_id
            
            stack.append((i, temp))

        return results