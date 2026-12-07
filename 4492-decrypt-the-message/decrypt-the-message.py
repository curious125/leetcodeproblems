class Solution:
    def decryptMessage(self, s: str) -> str:
        res = []
        for tk in s.split():
            word,key = tk.split('#')
            key = int(key)%26
            dec = ''
            for i in word:
                nec = chr((ord(i) - ord('a')-key)%26 + ord('a'))
                dec += nec
            res.append(dec)
        return " ".join(res)