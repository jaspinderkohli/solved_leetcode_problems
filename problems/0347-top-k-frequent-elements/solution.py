class Solution(object):
    def topKFrequent(self, nums, k):
        """
        Return the k most frequent elements in nums.

        Approach: bucket sort by frequency.
        Time:  O(n), since each step touches every element at most once.
        Space: O(n), for the dict and the buckets.

        Running example used in the comments below:
            nums = [4, 1, -1, 2, -1, 2, 3], k = 2
            Expected output: [-1, 2] (any order)
        """

        # ---------------------------------------------------------------
        # Step 1: Count how often each number appears.
        #   key   = the number
        #   value = how many times it shows up
        #
        # Example:
        #   nums = [4, 1, -1, 2, -1, 2, 3]
        #   dic  = {4: 1, 1: 1, -1: 2, 2: 2, 3: 1}
        # ---------------------------------------------------------------
        dic = {}
        for x in nums:
            if x not in dic:
                dic[x] = 1      # first time seeing x
            else:
                dic[x] += 1     # seen before, bump the count

        # ---------------------------------------------------------------
        # Step 2: Create empty buckets, where index = frequency.
        #   No number can appear more than len(nums) times, so we need
        #   len(nums) + 1 slots (index 0 is unused but keeps math simple).
        #
        # Example: len(nums) = 7, so 8 buckets:
        #   buckets = [[], [], [], [], [], [], [], []]
        #   index:      0   1   2   3   4   5   6   7
        # ---------------------------------------------------------------
        buckets = [[] for _ in range(len(nums) + 1)]

        # ---------------------------------------------------------------
        # Step 3: Drop each number into the bucket matching its count.
        #   i = the number, x = its count
        #
        # Example:
        #   4 appears 1 time  -> buckets[1] gets 4
        #   1 appears 1 time  -> buckets[1] gets 1
        #  -1 appears 2 times -> buckets[2] gets -1
        #   2 appears 2 times -> buckets[2] gets 2
        #   3 appears 1 time  -> buckets[1] gets 3
        #
        #   buckets = [[], [4, 1, 3], [-1, 2], [], [], [], [], []]
        #   index:      0      1         2      3   4   5   6   7
        # ---------------------------------------------------------------
        for i, x in dic.items():
            buckets[x].append(i)

        # ---------------------------------------------------------------
        # Step 4: Walk the buckets from highest frequency down,
        #   collecting numbers until we have k of them.
        #   range(len(buckets) - 1, 0, -1) goes 7, 6, 5, ..., 1
        #
        # Example (k = 2):
        #   count 7..3 -> empty, skip
        #   count 2    -> add -1 (result = [-1])
        #              -> add 2  (result = [-1, 2]) -> len == k, return!
        # ---------------------------------------------------------------
        result = []
        for count in range(len(buckets) - 1, 0, -1):
            for num in buckets[count]:
                result.append(num)
                if len(result) == k:
                    return result
