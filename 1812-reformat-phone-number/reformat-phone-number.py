class Solution:
    def reformatNumber(self, number: str) -> str:
        a = ""
        for i in number:
            if i.isdigit():
                a+=i
        res = []
        i = 0
        n = len(a)
        while n-i>4:
            res.append(a[i:i+3])
            i+=3
        rem = n-i
        if rem == 4:
            res.append(a[i:i+2])
            res.append(a[i+2:i+4])
        else:
            res.append(a[i:])
        return "-".join(res)