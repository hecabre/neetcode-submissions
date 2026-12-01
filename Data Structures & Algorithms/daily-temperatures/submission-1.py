class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = [] 

        for temp in range(len(temperatures)):
            while stack and temperatures[temp] > temperatures[stack[-1]]:
                element = stack.pop()
                res[element] = temp - element
                
            stack.append(temp)
        return res