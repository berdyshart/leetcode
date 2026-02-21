class Solution:
    def longestPalindrome(self, s: str) -> str:
        def update_answer(maxx, itr1, itr2):
            if itr2 - itr1 > maxx:
                return True
            return False

        maxx = 0
        itr1, itr2 = 0, 2
        length = len(s)
        answer = s[0]

        if s == s[::-1]:
            return s

        while itr1 < length - 1:
            temp = itr2 - itr1
            coor2 = itr1 + temp // 2
            if (temp) % 2 == 0:
                substr1 = s[itr1:coor2]
                substr2 = s[itr2 - 1:coor2 - 1:-1]
                if substr1 == substr2:
                    if update_answer(maxx, itr1, itr2):
                        maxx = temp
                        answer = substr1 + substr2[::-1]
            else:
                substr1 = s[itr1:coor2]
                substr2 = s[itr2 - 1:coor2:-1]
                if substr1 == substr2:
                    if update_answer(maxx, itr1, itr2):
                        maxx = temp
                        answer = substr1 + s[coor2] + substr2[::-1]
            if itr2 < length:
                itr2 = itr2 + 1
            else:
                itr1 = itr1 + 1
                itr2 = itr1 + 2
        return answer

print(Solution().longestPalindrome("bababa"))
