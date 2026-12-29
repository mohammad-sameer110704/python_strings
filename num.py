def largeOddNum(self, s: str) -> str:
        #your code goes her
        s = s.lstrip("0")
        lon=""
        for i in range(0,len(s)):
            if s[0:i+1] > lon and  int(s[0:i+1]) % 2 != 0 :
                lon = s[0:i+1]
        return lon