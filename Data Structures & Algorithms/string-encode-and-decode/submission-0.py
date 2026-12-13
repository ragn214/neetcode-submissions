class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for word in strs:
            encoded_string += str(len(word))
            encoded_string += "#"
            encoded_string += word

        return encoded_string


    def decode(self, s: str) -> List[str]:
        
        len_start = 0
        len_end = 0
        decoded_string = []

        while len_end < len(s):
            char = s[len_end]

            if char == "#":
                stringlen = int(s[len_start:len_end])
                decoded_string.append(s[len_end+1:len_end + stringlen + 1])
                len_start = len_end + stringlen + 1
                len_end = len_start

            if char != "#":
                len_end += 1

        
        return decoded_string