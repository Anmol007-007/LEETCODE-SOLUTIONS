class Solution:
    def calculate(self, s: str) -> int:
        ans,num,sign=0,0,1
        stack=[sign]
        for c in s:
            if c.isdigit():
                num=num*10+int(c)
            elif c=="(":
                stack.append(sign)
            elif c==")":
                stack.pop()
            elif c in "+-":
                ans+=sign*num
                sign = (1 if c=="+" else -1)*stack[-1]
                num=0
        return ans+sign*num

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna