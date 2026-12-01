class Solution:
    def trap(self, height: List[int]) -> int:
        # Los valores a los extremos no pueden tener agua
        # Algo como stack o pila para guardar el anterior y ver la diferencia
        # Hasta que exista un valor mayor o igual al valor maximo que tenga en mi pila
        # Hago la suma
        # Parecido a daily temperatures porque tenemos una monotoly stack con menores descendentes
        # Ejemplo 1 = [0,2,0,3,1,0,1,3,2,1]
        # Ejemplo 2 = [5, 1, 3, 1, 2]
        left_maxs = [0]
        right_maxs = [0]
        current_max = 0
        water = 0
        for left in range(1, len(height)):
            current_max = max(current_max, height[left - 1])
            left_maxs.append(current_max)

        current_max = 0
        for right in range(len(height) - 2, -1, -1):
            current_max = max(current_max, height[right + 1])
            right_maxs.append(current_max)
        right_maxs.reverse()
        for i in range(1, len(height)):
            current_water = min(left_maxs[i], right_maxs[i]) - height[i]
            if current_water > 0:
                water += current_water
                    
                    

        return water
               
        


            
