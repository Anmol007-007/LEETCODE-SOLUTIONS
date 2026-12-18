class Solution:
    def solver(self,a,b,op):
            if op=="+":
                return a+b
            elif op=="-":
                return a-b
            elif op=="*":
                return a*b
            return int(a/b)
    def evalRPN(self, tokens: list[str]) -> int:
        ans=[]
        
        for i in tokens:
            if len(i)==1 and ord(i)<48:
                b=ans.pop()
                a=ans.pop()
                operator=i
                solved=self.solver(a,b,operator)
                ans.append(solved)
            else:
                ans.append(int(i))
        return ans.pop()

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna