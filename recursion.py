reverseword = []

def ispalindrome(word):
    wordlength = len(word)
    while wordlength>=0:
        thisletter= word[wordlength-1]
        wordlength-=1
        reverseword.append(thisletter)

    reverseword.pop(wordlength)
    if ("".join(reverseword) == word):
        ispalindrome = True
    else:
        ispalindrome = False
    print(ispalindrome)

ispalindrome("lol")