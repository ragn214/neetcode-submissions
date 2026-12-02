class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        num_freq = {}
        for num in nums:
            if num in num_freq:
                num_freq[num] += 1
            else:
                num_freq[num] = 1
        # print(num_freq)
        # res = []
        # for number in num_freq:
        #     res.append(number)
        res = list(num_freq)
        res.sort(key=num_freq.get)
        return res[-k:]