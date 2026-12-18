class Solution(object):
    def sortPeople(self, names, heights):
        return [people for height, people in sorted(zip(heights, names), reverse=True)]