# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if pairs == []:
            return []

        res = [pairs.copy()]
        sorted_len = 1
        while sorted_len < len(pairs):
            print(f'sorted_len = {sorted_len}')
            print(len(pairs))
            curr = pairs[sorted_len]
            print(f'curr.key = {curr.key}')
            for index, pair in enumerate(pairs[:sorted_len]):
                # print(f'pair key = {pair.key} -- pairs[:sorted_len] = {pairs[sorted_len].key}')
                if curr.key < pair.key:
                    print(f'index = {index}. curr.key = {curr.key} and pair.key = {pair.key}')
                    pairs.insert(index, curr)
                    pairs.pop(sorted_len+1)
                    # sorted_len += 1
                    # res.append(pairs.copy())
                    print(f"curr key is < pair key and {pairs.copy}")
                    break
            res.append(pairs.copy())
            sorted_len+=1
                
        return res