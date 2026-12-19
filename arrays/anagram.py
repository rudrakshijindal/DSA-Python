class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a=list(s)
        m=list(t)
        for i in range(len(a)):
            for j in range(i+1,len(a)):
                if(a[j]>a[i]):
                    a[i],a[j]=a[j],a[i]
        s="".join(a)
        for i in range(len(t)):
            for j in range(i+1,len(t)):
                if(m[j]>m[i]):
                    m[i],m[j]=m[j],m[i]
        t="".join(m)
        if(s==t):
            return True
        else:
            return False
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        d={}
        for i in s:
            d[i]=d.get(i,0)+1
        for i in t:
            d[i]=d.get(i,0)-1
        for i in d:
            if(d[i]!=0):
                return False
        return True
            
