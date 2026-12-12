# wordle in python
guessword = ["h", "a", "p", "p", "y"]
print("Welcome to wwordly, try to guess the 5 letter word (NO CAPS)")


for i in range (0, 5):
    q = input("enter you 5 letter guess")
    a = list(q)
    print(a)
    length = len(a)
    if length != 5:
        print("Please enter only 5 letter guess word")
        quit()
    else:
        for i in range (0, 5):
            if a[i] == guessword[i]:
                print(a[i].upper())
            elif a[i] in guessword:
                print(a[i])
            else:
                print(".")
