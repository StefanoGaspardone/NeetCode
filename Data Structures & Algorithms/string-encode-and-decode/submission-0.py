class Solution:

    def encode(self, strs: List[str]) -> str:
        strings = ""

        for s in strs:
            n = len(s)
            strings = f"{strings}{n}#{s}"

        return strings

    def decode(self, s: str) -> List[str]:
        strings = []

        i = 0
        n = ""
        found = False
        while i < len(s):
            if not found:
                if s[i] != "#":
                    n = f"{n}{s[i]}"
                else:
                    found = True

                i += 1
            else:
                n = int(n)

                if n == 0:
                    strings.append("")
                else:
                    strings.append(s[i : i+n])

                found = False
                i += n
                n = ""

        if found:
            strings.append("")

        return strings