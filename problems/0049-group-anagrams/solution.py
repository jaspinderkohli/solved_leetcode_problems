class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        """
            inp = ["east","seat","teas", "peas"]
            op =  [["peas"], ["east","seat","teas"]]

            ques what is anagram??

            same count of words and length
        
        """
        dic = {}
        for i,x in enumerate(strs):
            sorted_word = "".join(sorted(x))
            if sorted_word not in dic.keys():
                dic[sorted_word] = [x]
            else:
                dic[sorted_word].append(x) 

        return [x for x in dic.values()]
        
