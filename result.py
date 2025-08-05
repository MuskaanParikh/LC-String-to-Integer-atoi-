import math 

def myAtoi(self, s: str) -> int:
        answer = ''
        s = s.strip()
        
        for i in s:
            if (i == '0' and answer == '') or i.isalpha() or i in [',', '.']: break
            if (i == '-' or i == '+') or i.isnumeric(): 
                if i == '+': continue
                else: answer = answer + i

        if len(s) > 2: 
            if not s[1].isnumeric() and not s[0].isnumeric(): return 0

        if answer == '' or answer == '-':
            return 0
        else:
            int32bit = round(math.pow(2,31))
            if abs(int(answer)) > int32bit: 
                if answer[0:1] == '-': return -int32bit 
                else: return int32bit
            else:
                return int(answer)
