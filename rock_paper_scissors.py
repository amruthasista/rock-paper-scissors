user=input('enter rock,paper or scissors:')
list1=['rock','paper','scissors']
import random
robot=random.choice(list1)
print(robot)
if robot=='rock':
    if user=='rock':
        print('TIE')
if robot=='paper':
    if user=='paper':
        print('TIE')
if robot=='scissors':
    if user=='scissors':
        print('TIE')
if robot=='rock':
    if user=='paper':
        print('YOU WON')
if robot=='paper':
    if user=='rock':
        print('ROBOT WON')
if robot=='paper':
    if user=='scissors':
        print('YOU WON')
if robot=='scissors':
    if user=='paper':
        print('ROBOT WON')
if robot=='scissors':
    if user=='rock':
        print('YOU WON')
if robot=='rock':
    if user=='scissors':
        print('ROBOT WON')