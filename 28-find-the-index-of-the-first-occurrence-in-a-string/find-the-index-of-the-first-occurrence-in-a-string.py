class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        return(haystack.find(needle))
        # x=len(needle)
        # n=0
        # while(haystack):
        #     word=haystack[0:x]
        #     if(needle==word):
        #         return n
        #         break;
        #     else:
        #         haystack=haystack[x:]
        #         n=x
                
        # return -1
                 
        