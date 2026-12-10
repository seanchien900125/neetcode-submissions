class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleets = []

        car_speed = [(position[i], speed[i]) for i in range(len(position))]
        car_speed = sorted(car_speed)[::-1]

        for i in range(len(car_speed)):

            interval = (target - car_speed[i][0]) / car_speed[i][1]
            fleets.append(interval)
            if len(fleets) >= 2 and fleets[-1] <= fleets[-2]:
                fleets.pop()

        return len(fleets)
