class Solution(object):
    def destCity(self, paths):
        start = set()

        for city in paths:
            start.add(city[0])
        
        for path in paths:
            if path[1] not in start:
                return path[1]