class Solution:
    def climbStairs(self, n: int) -> int:
        
        # if n <= 0:
        #     return 0
        # elif n == 1:
        #     return 1
        # elif n == 2:
        #     return 2 
        # return self.climbStairs(n-1) + self.climbStairs(n-2)
        one = 1
        two = 1

        for i in range(n-1):
            temp = one
            one = one + two
            two = temp
            
        return one