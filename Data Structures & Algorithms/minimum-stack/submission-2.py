class MinStack:
    def __init__(self):
        self._min = float("inf")
        self._stack = []

    def push(self, val: int) -> None:

        if not self._stack:
            self._min = val
            self._stack.append(0)
        else:
            self._stack.append(val - self._min)
            self._min = min(val, self._min)

    def pop(self) -> None:
        if not self._stack:
            return 
        val = self._stack.pop()

        if val < 0:
            self._min -= val

    def top(self) -> int:
        top = self._stack[-1]
        if top > 0:
            return self._min + self._stack[-1]
        else:
            return self._min

    def getMin(self) -> int:
        return self._min
