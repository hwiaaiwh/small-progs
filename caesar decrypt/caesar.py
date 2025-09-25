from string import ascii_lowercase as alphabet
import os

def strRaw(inp: str) -> list:
    out = []
    for c in inp:
        if c.isalpha() or c == " ":
            out.append(c.lower())
    return out

### Frequency analysis function (not used in final implementation) ###
# def getFreq(inp: list) -> dict:
#    freqDict = {}
#    for item in inp:
#        if item != " ":
#            if item in freqDict.keys():
#                freqDict[item] += 1
#            else:
#                freqDict[item] = 1
#    return dict(sorted(freqDict.items(), reverse=True, key=lambda i: i[1]))

def caesarShift(shift: int) -> list:
    newAlpha = []
    for i in range(0,len(alphabet)):
        newAlpha.append(alphabet[i+shift-26] if i+shift > 25 else alphabet[i+shift])
    return newAlpha

def decrypt(encrypted: str) -> None:
    pass

def main() -> None:
    with open(f"{os.path.dirname(__file__)}\\words.txt",'r') as f:
        words = f.read().splitlines()
        words.append('a')
    encrypted = str(input("Paste an encrypted English message below:\n"))
    raw = strRaw(encrypted)
    for c in range(0,25):
        shift = alphabet.index(alphabet[c])-1
        new = caesarShift(shift)
        decrypted = ""
        
        for i in raw:
            if i != " ":
                ind = alphabet.index(i)
                decrypted += new[ind]
            else:
                decrypted += " "
        
        for i in decrypted.split(' '):
            if i not in words:
                a = True
                break
        if a:
            a = False
            continue
        else:   
            print(f'Found a match: "{decrypted.capitalize()}."')
            a = True
            break
    if not a:
        print("Invalid sentence.")

if __name__ == '__main__':
    main()