class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        
        x=len(needle)
        n=0
        while(len(haystack)>=x):
            word=haystack[0:x]
            if(needle==word):
                return n
                
            else:
                haystack=haystack[1:]
                n+=1
                
        return -1
                 
        