class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
    # Input: target = 10, position = [4,1,0,7], speed = [2,2,1,1]
            # Time:                                 # Steps needed = round_up((target - start)/speed)
            # 0, 1, 2, 3, 4, 5
    # Car 3   0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10        round_up((10-0)/1) = 10
    # Car 2   1, 3, 5, 7, 9, 11                       round_up((10-1)/2) = 5
    # Car 1   4, 6, 8, 10                             round_up((10-4)/2) = 3
    # Car 4   7, 8, 9, 10                             round_up((10-7)/1) = 3
    # Output = 3
        position_speed = sorted([(position[i],speed[i]) for i in range(len(position))], key=lambda x: x[0], reverse=True)
        time = (target-position_speed[0][0])/position_speed[0][1]
        stack = [time]

        for i in range(1, len(position_speed)):
            position, speed = position_speed[i]
            time = (target-position)/speed
            if time > stack[-1]:
                stack.append(time)
        return len(stack)