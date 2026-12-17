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
            elif openning_brackets and char==dict_parentheses[openning_brackets[-1]] :
                openning_brackets.pop()
                #if char!=dict_parentheses[openning_brackets[-1]]:
            else:    
                return False          
        return True if not openning_brackets else False                 

                

        