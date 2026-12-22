class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        stack = []
        result = [0] * len(temperatures)
        for idx, temp in enumerate(temperatures):
            while(len(stack) > 0 and stack[-1][0] < temp):
                    _, id_prev = stack.pop()
                    result[id_prev] = idx - id_prev
            stack.append((temp, idx))
        return result

