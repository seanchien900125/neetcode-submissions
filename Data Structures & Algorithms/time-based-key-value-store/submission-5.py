class TimeMap:

    def __init__(self):
        self._data = defaultdict(list)
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        self._data[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:

        if key not in self._data:
            return ""
        
        time_data = self._data[key]
        #time_data.sort()
        l, r = 0, len(time_data) - 1
        first_t, res_d = time_data[0]
        if first_t > timestamp:
            return ""

        while l <= r:
            m = (l+r) // 2
            t, d = time_data[m]

            if t > timestamp: 
                r = m - 1
            elif t < timestamp:
                res_d = d
                l = m + 1
            else:
                return d
        
        return res_d


        
