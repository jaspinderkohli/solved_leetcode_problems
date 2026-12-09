class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        # step 1 make a dict for count of each
        dic = {}
        for x in nums:
            if x not in dic:
                dic[x] = 1
            else:
                dic[x] += 1

        # empty ans_arr to hold values
        buckets = [ [] for _ in range(len(nums)+1)]

        # Step 3: Drop each number into the bucket matching its count.
        #   i = the number, x = its count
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
        for count in range(len(buckets) -1, 0, -1):
            for num in buckets[count]:
                result.append(num)
                if len(result) == k:
                    return result

