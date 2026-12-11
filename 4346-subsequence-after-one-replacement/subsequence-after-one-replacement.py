class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)
        if n > m:
            return False

        # 1. Earliest match index in t for each prefix s[0..i]
        pref = [m] * n
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                pref[i] = j
                j += 1
            else:
                break

        # Already a subsequence with 0 replacements
        if pref[n - 1] < m:
            return True

        # 2. Latest match index in t for each suffix s[i..n-1]
        suff = [-1] * n
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        # 3. Try replacing s[i] using a gap between pref[i-1] and suff[i+1]
        for i in range(n):
            left = pref[i - 1] if i > 0 else -1
            right = suff[i + 1] if i + 1 < n else m
            
            # Ensure prefix matched (left < m), suffix matched (right >= 0),
            # and at least 1 character exists between them in t
            if left < m and right >= 0 and left + 1 < right:
                return True

        return False