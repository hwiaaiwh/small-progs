from string import ascii_lowercase as alphabet
import os
import argparse

# til github copilot exists
# dw i only use it to write comments

# Global variable to track if a valid decryption was found
found = False

# Argument parser setup
argparser = argparse.ArgumentParser(description="Decrypt a Caesar cipher encrypted message.")
argparser.add_argument("-d", "--decrypt", type=str, help="The encrypted message to decrypt (enclosed in quotes).")
args = argparser.parse_args()

### Function to clean and prepare the input string ###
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

### Function to generate a shifted alphabet based on the Caesar cipher shift ###
def caesarShift(shift: int) -> list:
    newAlpha = []
    for i in range(0,len(alphabet)):
        newAlpha.append(alphabet[i+shift-26] if i+shift > 25 else alphabet[i+shift])
    return newAlpha

### Main decryption function ###
def decrypt(encrypted: str) -> str:
    with open(f"{os.path.dirname(__file__)}\\words.txt",'r') as f:
        words = f.read().splitlines()
    decrypted = ""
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
                found = False
                break
        if not found:
            found = True
            # the found variable is my spaghetti code please help idk how it works but it does
            continue
        else:   
            print(f'Found a match: "{decrypted.capitalize()}."')
            found = True
            break
    if not found:
        print("Cannot find a valid English sentence. Exiting.")
    return decrypted

### Main function to handle input and output ###
def main() -> None:
    encrypted = args.decrypt if args.decrypt else str(input("Paste an encrypted English message below:\n"))
    decrypt(encrypted)

if __name__ == '__main__':
    main()