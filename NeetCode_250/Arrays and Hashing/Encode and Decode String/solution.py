class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for s in strs:
            encoded_string += str(len(s)) + "#" + s
        return encoded_string

    def decode(self, s: str) -> List[str]:
        decoded_string = []
        i = 0
        while i < len(s):
            if s[i].isdigit():
                num = ""
                while s[i] != "#":
                    num += s[i]
                    i += 1
                i += 1
                length = int(num)
                decoded_string.append(s[i:i+length])
                i += length
            else:
                i += 1
        return decoded_string