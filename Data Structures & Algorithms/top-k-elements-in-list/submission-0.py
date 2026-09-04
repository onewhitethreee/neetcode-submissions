class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        res = []
        count = defaultdict(int)
        for i in nums:
            count[i] += 1
        for i in range(k):
            max_value = max(count, key=count.get)
            res += [max_value]
            del count[max_value]
        return res