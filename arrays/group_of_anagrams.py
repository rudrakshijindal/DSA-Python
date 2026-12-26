class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
       ans=[]
       for i in range(len(strs)):
        if any(strs[i] in group for group in ans):
            continue
        temp=[strs[i]]
        for j in range(i+1,len(strs)):
            if(sorted(strs[i])==sorted(strs[j])):
                temp.append(strs[j])
        ans.append(temp)
       return ans


class Solution:
    def groupAnagrams(self, strs):
        d = {}

        for i in range(len(strs)):
            key = ''.join(sorted(strs[i]))

            if key not in d:
                d[key] = []

            d[key].append(strs[i])

        return list(d.values())
