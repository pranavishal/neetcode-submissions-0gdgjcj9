class Solution:
    def isValid(self, s: str) -> bool:
        bracket_map = {')' : '(', '}' : '{', ']' : '['}
        curr_stack = []
        for bracket in s:
            if bracket in bracket_map:
                if curr_stack and curr_stack.pop() == bracket_map[bracket]:
                    continue
                else:
                    return False
            else:
                curr_stack.append(bracket)
        
        return len(curr_stack) == 0

        