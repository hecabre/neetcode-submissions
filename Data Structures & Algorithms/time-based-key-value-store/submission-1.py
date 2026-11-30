class TimeMap:

    def __init__(self):
        # Timestamp guardara los valores detiempo para busqueda
        # Time map guardara indices del tiemstap
        self.time_map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.time_map:
            self.time_map[key] = [(value, timestamp)]
        else:
            self.time_map[key].append((value, timestamp))
        

    def get(self, key: str, timestamp: int) -> str:
       
        if key in self.time_map:
            times = self.time_map[key]
            right = len(times) - 1
            left = 0
            
            if times[0][1] > timestamp:
                return ""

            while left <= right:
                mid = (left + right) // 2
                if times[mid][1] == timestamp:
                    return times[mid][0]
                elif times[mid][1] < timestamp:
                    left = mid + 1
                else:
                    right = mid - 1
            return times[right][0]
        else:
            return ""
        