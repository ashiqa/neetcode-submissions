class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        pos_time = []
        for i, pos in  enumerate(position):
            pos_time.append((pos, (target - pos) / speed[i]))
        stack = []
        pos_time.sort(key = lambda x: x[0])

        for p, t in pos_time:
            while len(stack) > 0 and t >= stack[-1]:
                stack.pop()
            stack.append(t)
        return len(stack)