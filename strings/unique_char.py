def firstUniqChar(self, s: str) -> int:
        freq = {}

        for ch in s:
            freq[ch] = freq.get(ch, 0) + 1

        for i, ch in enumerate(s):
            if freq[ch] == 1:
                return i

        return -1

# backspace string compare
def backspace_compare(s, t):
     def build(string):
          stack = []
          for ch in string:
               if ch == '#':
                    if stack:
                         stack.pop()
                    else:
                         stack.append(ch)
          return "".join(stack)
     return build(s) == build(t)    
print(backspace_compare("ab#c", "ad#c")) 


def is_valid(s):
     stack = []
     mapping={')':'(', '}':'{', ']':'['}
     for ch in s:
          if ch in mapping: # closing bracket
               if not stack or stack[-1] != mapping[ch]:
                    return False
               stack.pop()
          else:
               stack.append(ch)
     return len(stack) == 0               