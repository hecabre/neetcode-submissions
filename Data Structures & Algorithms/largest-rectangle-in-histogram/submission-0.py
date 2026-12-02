class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Suffix prefix me suena esto
        """
        two pointers tal vez?
        pero debemos de tener un minimo porque eso limita h
        pero tambien podemos tener area de 1 elemento siendo width 1 y h el valor
        stack
        tener el primer valor caclular area con ese, despues ponemos el otro          
        y calculamos el area, siendo min entre el primero y el segundo, si son iguales en h o mayor se quedan, sino pop

        """
        heights.append(0)
        if not heights:
            return 0
        stack = []
        area = 0
        current_area = 0
        for height in range(len(heights)):
            if not stack:
                stack.append(height)
                current_area = heights[height]
                area = max(area, current_area)
            else:
               while stack and heights[stack[-1]] > heights[height]:
                    last = stack.pop()
                    if stack:
                        width = height - (stack[-1] + 1)
                        current_area = heights[last] * width
                        area = max(current_area, area)
                    else:
                        width = height
                        current_area = width * heights[last]
                        area = max(current_area, area)
                   
               stack.append(height)
              
        return area