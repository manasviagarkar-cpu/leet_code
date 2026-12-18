class Solution:
    def sortPeople(self, names: list[str], heights: list[int]) -> list[str]:
        people=[]
        for i in range(len(names)):
            people.append((heights[i],names[i]))
        people.sort(reverse=True)
        ans=[]
        for age,names in people:
            ans.append(names)
        return ans