class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = []

        for num in tokens:
            if num == "+":
                num_2 = result.pop()
                num_1 = result.pop()
                result.append(int(num_2) + int(num_1))
            elif num == "-":
                num_2 = result.pop()
                num_1 = result.pop()
                result.append(int(num_1) - int(num_2))
            elif num == "*":
                num_2 = result.pop()
                num_1 = result.pop()
                result.append(int(num_1) * int(num_2))
            elif num == "/":
                num_2 = result.pop()
                num_1 = result.pop()
                result.append(int(num_1) / int(num_2))
            else:
                result.append(int(num))
        return int(result[0])