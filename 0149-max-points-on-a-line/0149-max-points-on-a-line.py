class Solution:
    def maxPoints(self, points: list[list[int]]) -> int:
        if len(points)<=2:
            return len(points)
        ans=1
        def find_slope(p1,p2):
            x1,y1=p1
            x2,y2=p2
            if x1-x2==0:
                return inf
            return (y1-y2)/(x1-x2)

        for i,p1 in enumerate(points):
            slopes=defaultdict(int)
            for j,p2 in enumerate(points[i+1:]):
                slope=find_slope(p1,p2)
                slopes[slope]+=1
                ans=max(ans,slopes[slope])
        return ans+1
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna