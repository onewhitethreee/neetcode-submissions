class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        dic = {}
        dic_2 = {}
        for i in s:
            dic[i] = dic.get(i, 0) + 1
        for i in t:
            dic_2[i] = dic_2.get(i, 0) + 1
        if dic == dic_2:
            return True
        else:
            return False