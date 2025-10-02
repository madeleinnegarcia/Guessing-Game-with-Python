import random
glosary="words.txt"
words=[]
with open(glosary,"r",encoding="utf-8") as clean_glosary:
    line=clean_glosary.read()
    words=line.splitlines()

day_word=random.choice(words).lower()
space_word=["_"]*len(day_word)
attempts=len(day_word)+5
while attempts > 0 :
    print("Current Word: " + " ".join(space_word))
    current_letter=input("Enter a letter: ")
    current_letter=current_letter.lower()
    if current_letter in day_word:
        for j in range(len(day_word)):
            if day_word[j]==current_letter:
                space_word[j]=current_letter
            else:
                pass
        print(f"¡¡Great guess!! Attempts left: {attempts-1}")
        attempts-=1
        if "".join(space_word)==day_word:
            print("Current Word: " + " ".join(space_word))
            print(f"Congratulations!! You guessed the word: {day_word}")
            break
        else:
            pass
    else:
        attempts-=1
        print(f"Wrong guess! Attempts left: {attempts}")\
    
if attempts ==0:
    print(f"You've run out of attempts! The word was: {day_word}")
else:
    pass