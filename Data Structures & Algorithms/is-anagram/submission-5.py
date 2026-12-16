class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        hset1={}
        hset2={}
        for i in range(len(s)):
            hset1[s[i]]=hset1.get(s[i],0)+1
            hset2[t[i]]=hset2.get(t[i],0)+1
        return hset1==hset2