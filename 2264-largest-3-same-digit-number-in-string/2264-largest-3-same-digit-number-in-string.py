class Solution(object):
    def largestGoodInteger(self, num):
        result = ""

        for i in range(len(num) - 2):
            if num[i] == num[i+1] == num[i+2]:
                if num[i] * 3 > result:
                    result = num[i] * 3

        return result