class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:
        
        shortest = len(wordsDict)

        index1 = -1
        index2 = -1

        for i, word in enumerate(wordsDict):
            if word == word1:
                index1 = i
            elif word == word2:
                index2 = i
            if index1 != -1 and index2 != -1:
                shortest = min(shortest, abs(index1 - index2))

        return shortest