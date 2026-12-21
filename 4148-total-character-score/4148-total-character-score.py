class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:
        count=0
        hash=defaultdict(int)
        for i in range(len(chars)):
            hash[chars[i]]+=limits[i]
        
        print(hash)
        
        for i in word:
            if hash[i]>0:
                count+=1
                hash[i]-=1
        return count

        