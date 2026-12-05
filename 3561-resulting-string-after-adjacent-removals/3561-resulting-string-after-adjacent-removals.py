class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack:
                prev = stack[-1]

                if (ord(ch) - ord(prev)) % 26 in (1, 25):
                    stack.pop()
                    continue

            stack.append(ch)

        return "".join(stack)