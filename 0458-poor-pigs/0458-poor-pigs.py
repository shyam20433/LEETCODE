class Solution:
    def poorPigs(self, buckets: int, minutesToDie: int, minutesToTest: int) -> int:
        pigs=0
        outcome=minutesToTest//minutesToDie +1
        while outcome**pigs<buckets:
            pigs+=1
        return pigs
        