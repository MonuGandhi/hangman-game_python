import random

print("welcome to hangman game")

words=["hacker","pyhton","bounty","random","cyber"]

secret_word=random.choice(words)
print(secret_word)

diplay_word=[]
for letter in secret_word:
    diplay_word+="_"
print(diplay_word)    

num=0 # to check how many guesses are left 

game_over=False
while not game_over:
    guess=input("guess the secret word: ").lower()
    

    for position in range(len(secret_word)):
        
        letter =secret_word[position]

        if letter in guess:

            diplay_word[position]=letter
    
    if guess not in secret_word:
        num+=1
        guess_left=5-num
        print(f"you have only {guess_left} guesses left")
        if num>=5:
            print("you loser")
            game_over=True
      
    print(diplay_word)

    if "_" not in diplay_word:
        game_over=True
        print("you win")   


    

        
        


