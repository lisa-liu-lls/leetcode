class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            left = (i == 0) or (flowerbed[i-1] == 0)
            right = (i == len(flowerbed)-1) or (flowerbed[i+1] == 0)
            if flowerbed[i] == 0 and right and left:
                n -= 1
                flowerbed[i] = 1
                if n <= 0:
                    return True
        return n <= 0