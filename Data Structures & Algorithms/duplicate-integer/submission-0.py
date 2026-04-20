class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_hash_set = set()
        for n in nums:
            if n not in my_hash_set:
                my_hash_set.add(n)
            else:
                return True
        return False
        