class Solution:
    def isValid(self, s: str) -> bool:
        
        dict_parentheses={
            '{':'}',
            '(':')',
            '[':']'
        }
        openning_brackets=[]

        for char in s :
            if char in dict_parentheses.keys():
                openning_brackets.append(char)
            elif openning_brackets:
                if char!=dict_parentheses[openning_brackets[-1]]:
                     return False 
                elif char==dict_parentheses[openning_brackets[-1]]: 
                     openning_brackets.pop()
            else:
                return False         
        if not openning_brackets:
            return True
        else:
            return False                 

                

        