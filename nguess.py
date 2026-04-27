import random
guess = int(input('guess=')) 
print('Your guess is', guess) 

answer = random.randint(1,1000)
if guess == answer :
    print('Good guess') 
elif guess < answer: 
    print('Too Low')
else:
    print('Too high')

