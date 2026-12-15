class Solution:
    def isNumber(self, s: str) -> bool:
        seen_digit = False
        seen_dot = False
        seen_exponent = False

        for i, ch in enumerate(s):
            if '0' <= ch <= '9':
                seen_digit = True

            elif ch in '+-':
                if i != 0 and s[i - 1] not in 'eE':
                    return False

            elif ch == '.':
                if seen_dot or seen_exponent:
                    return False
                seen_dot = True

            elif ch in 'eE':
                if seen_exponent or not seen_digit:
                    return False
                seen_exponent = True
                seen_digit = False

            else:
                return False

        return seen_digit