class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        """
    v    1 2     2     1        
    x    0 1     4     7        
        ----------------------
        0 1 2 3 4 5 6 7 8 9 10
        7, 1 = 10 en 3 iteraciones
        4, 2 = 10 en 3 iteraciones
        1, 2 = 10 en 5 iteraciones
        10 - 7 / 1 = 3
        10 - 4 / 2 = 3
        10 - 1 / 2 = 5
        10 - 0 / 1 = 10
        x target - x  / velocidad
        
        target = 10

        3     2    
        1     4            
        1 2 3 4 5 6 7 8 9 10
        """   
     
        cars = list(zip(position, speed))
        """
        (target - position) / speed = iteraciones
        --(10 - 4) = 6 / 2 = 3
        Independiente (10 - 1) = 9 / 2 = 4.5 = 5
        Independiente (10 - 0) = 10 / 1 = 10
        --(10 - 7) = 3 / 1 = 3
        """
        stack = []
        cars.sort(reverse=True)
        for car in cars:
            iterations = (target - car[0]) / car[1]
            if not stack:
                stack.append(iterations)
            elif stack and stack[-1] < iterations:
                stack.append(iterations)
        return len(stack)
     