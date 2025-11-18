# 93. 复原 IP 地址
# https://leetcode.cn/problems/restore-ip-addresses/
from typing import List

class Solution:
    def restoreIpAddresses(self, s: str) -> List[str]:
        def isValidIp(ip):
            # ip = int(ip)
            if not ip:
                return False
            if int(ip) < 0 or int(ip) > 255:
                return False
            if len(ip)>1 and ip[0]=='0':
                return False
            return True

        result = []
        path = []
        n = len(s)
        if n < 4 or n > 16:
            return result
        def backtrack(start):
            if start == n and len(path) == 4:
                result.append(".".join(path))
                return

            for i in range(start,n):
                if isValidIp(s[start:i+1]):
                    path.append(s[start:i+1])
                    backtrack(i+1)
                    path.pop()
        backtrack(0)
        return result

sol = Solution()
print(sol.restoreIpAddresses("25525511135"))


