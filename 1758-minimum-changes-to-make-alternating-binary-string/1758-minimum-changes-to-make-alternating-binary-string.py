class Solution(object):
    def minOperations(self, s):
        count1 = count2 = 0
        k = len(s)

        for i in range(k):
            if s[i] == str(i % 2):
                count1 +=1
            
            if s[i] == str(1 - (i % 2)):
                count2 += 1
        
        return min(count1, count2)