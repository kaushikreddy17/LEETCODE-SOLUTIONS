class Solution:
    def interpret(self, command: str) -> str:
        stack=[]
        ans=''
        for i in command:
            if i==")":
                if stack[-1]=='(':
                    stack.pop()
                    stack.append('o')
                elif stack[-1]!='(':
                    while stack[-1]!='(':
                        x=stack.pop()
                        ans+=x
                    stack.pop()
                    for i in ans[::-1]:
                        stack.append(i)
                    ans=''
            else:
                stack.append(i)
        return "".join(stack)
            





        
            
            
            



            