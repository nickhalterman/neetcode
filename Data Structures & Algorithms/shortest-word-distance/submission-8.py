class Solution:
    def shortestDistance(self, wordsDict: List[str], word1: str, word2: str) -> int:

        shortest = len(wordsDict) # The shortest distance can be any larger than the length of wordsDict

        index1 = -1
        index2 = -1

        for i, word in enumerate(wordsDict):
            if word1 == word:
                index1 = i
            elif word2 == word:
                index2 = i
            if index1 != -1 and index2 != -1:
                shortest = min(shortest, abs(index1 - index2))

        return shortest