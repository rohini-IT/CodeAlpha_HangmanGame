import random
words=["apple","banana","grape","mango","orange"]
word=random.choice(words)
guessed_word=["_"]*len(word)
attempts=6
used_letters=[]
print("🎮Welcome to Hangman Game!")
while attempts>0 and "_" in guessed_word:
    print("\nWord:","".join(guessed_word))
    print("Used letters:",used_letters)
    print("Attempts left:",attempts)
    guess=input("Enter a letter:").lower()
    if guess in used_letters:
        print("⚠️Already used this letter!")
        continue
    used_letters.append(guess)
    if guess in word:
        print("✅Correct guess!")
        i=0
        while i<len(word):
            if word[i]==guess:
                guessed_word[i]=guess
            i+=1
    else:
        print("❌Wrong guess!")
        attempts-=1
if "_" not in guessed_word:
    print("\n🎉You won! Word is:",word)
else:
    print("\n💀You lost! Word was:",word)