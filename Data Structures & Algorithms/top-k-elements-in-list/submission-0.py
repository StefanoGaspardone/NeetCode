class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freqs = {}

        for num in nums:
            freqs[num] = freqs.get(num, 0) + 1

        freqs = sorted(freqs.items(), key = lambda x: x[1], reverse = True)
        
        lst = []
        for i in range(k):
            lst.append(freqs[i][0])

        return lst 