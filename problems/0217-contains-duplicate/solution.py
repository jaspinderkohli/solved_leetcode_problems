class Solution(object):
    def containsDuplicate(self, nums):
        """
        :type nums: List[int]
        :rtype: bool
        """
        """
        inp = [1,2,3,1]

        wf = 


        """
        dic = {}
        for x in nums:
            if x not in dic:
                dic[x] = 1
            else:
                return True
        return False       
