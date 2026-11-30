class Solution:
    def reverseWords(self, s: str) -> str:
        s = s.split()
        output = []
        for i in range(len(s)-1, -1, -1):
                output.append(s[i])
        return ' '.join(output)