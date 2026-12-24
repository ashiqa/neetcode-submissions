class TimeMap:
    mp = {}
    def __init__(self):
        self.mp = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mp[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.mp:
            return ""

        arr = self.mp[key]
        lo, hi = 0, len(arr) - 1
        # T T T F F F
        while lo < hi:
            mid = (hi + lo + 1) // 2
            if arr[mid][0] <= timestamp:
                lo = mid
            else:
                hi = mid - 1
        if arr[lo][0] <= timestamp:
            return arr[lo][1]
        else:
            return ""
