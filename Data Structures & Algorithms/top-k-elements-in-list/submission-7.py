class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = defaultdict(int)
        for i in nums:
            count[i] += 1
        bukets = []
        for _ in range(len(nums) + 1):
            bukets.append([])
        for num, freq in count.items():
            bukets[freq].append(num)
        
        res = []
        for i in range(len(bukets) -1, 0, -1):
            for num in bukets[i]:
                res.append(num)
                if len(res) == k:
                    return res