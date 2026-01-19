print('Welcome to my computer quiz')

name  = input('What is your name: ')
playing = input('Do you want to play? ').lower()
score = 0

if playing != 'yes':
    quit()
    
print('Okay lets play:) ')

answer = input('What does cpu stands for? ').lower()

if answer == 'central proccesing unit':
    print('Correct!')
    score += 1

else:
    print('Wrong!')
    
answer = input('What is the best food in the world? ').lower()

if answer == 'shawrma':
    print('Correct!')
    score += 1

else:
    print('Wrong!')
    
answer = input('What is the biggest air palne in the world? ').lower()

if answer == 'airbus':
    print('Correct!')
    score += 1

else:
    print('Wrong!')
    
answer = input('what is the most containent that have coutnrys in the world ').lower()

if answer == 'africa':
    print('Correct!')
    score += 1

else:
    print('Wrong!')
    
d = input('do you want to know your score? ')

if d != 'yes':
    print(f'Ok as you want bye {name}')
   
else: 
    print(f'Your score is: {score}')
    print(f'Your score precentage is: {(score/4) * 100}%')
