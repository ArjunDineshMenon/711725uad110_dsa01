def is_valid(s):
  pairs = {")": "(", "]": "[", "}": "{"}
  stack = []
  for ch in s:
    if ch in pairs:
      if not stack or stack.pop() != pairs[ch]:
        return False
    else:
      stack.append(ch)
        
    # push opening brackets; a closing bracket must match the top
  return len(stack) == 0


for s in ["()", "()[]{}", "(]", "([)]", "{[]}"]:
    print(is_valid(s))
