# def vol(rad):
#     print(4/3*3.14*rad**3)

# def ran_check(num,low,high):
#     if num in range(low,high+1):
#         print(f'{num} is in the range between {low} and {high} ')


# ran_check(3,1,7)


# def up_low(s):
#     upper = 0
#     lower = 0 
#     for i in s :
#         if i.isupper():
#             upper += 1
#         elif i.islower():
#             lower += 1
#         else:
#             pass
    
#     print(f"numebr of Upper case characters: {upper}")
#     print(f'number of lower case characters: {lower}')

# s = "sajjad Zplghadr is Good Person and Nice men"
# up_low(s)


# def uniq_list(s):
#     print(set(s))

# s = [1,1,1,1,2,2,3,3,3,4,5,5,5,5,]
# uniq_list(s)

# def uniq_list(s):
#     k = []
#     for i in s : 
#         if i not in k :
#             k.append(i)
        
#     print(k)

# s = [1,1,1,1,2,2,3,3,3,4,5,5,5,5,]
# uniq_list(s)

# def multuplay(numebrs):
#     total = 1
#     for i in numebrs:
#         total = total * i
#     print(total)

# multuplay([1,2,5,-6])


# def palindrome(s):
#     s = s.replace(' ', '')
#     if s == s[::-1]:
#         print(f'that is great {s} is palindrome')
#     else:
#         print(f'ohhhhh,sorry {s}is nor palindrome')

# palindrome('nurses run')


# def user_choice():
#     choice = 'sajjad'
#     while choice.isdigit()==False or int(choice) not in range(1,10):
#         choice = input("Please enter a number(0-10): ")
#         if choice.isdigit()==False:
#             print("Sorry that is not digit")
#         elif int(choice) not in range(0,10):
#             print("Sorry that is not in range")
#     return int(choice)
# user_choice()



# //////////////////////////////////////////////////////////////////////
# def display(row1):
#     print(f'this row is here: {row1}')

# def position_choice():
#     choice = 'sajjad'
#     while choice not in ['0','1','2']:
#         choice = input("Pick a position (0,1,2): ")
#         if choice not in ['0','1','2']:
#             print("Sorry,invalid chois! ")
#     return int(choice)

# def replacement_choice(row1,position):
#     user_placement=input("Type a string to place at position: ")
#     row1[position]=user_placement
#     return row1

# def gameon_choice():
#     choice = 'sajjad'
#     while choice not in ['Y','N']:
#         choice = input("Keep playing?: ")
#         if choice not in ['Y','N']:
#             print("Sorry,invalid chois! ")

#     if choice=="Y":
#         return True
#     else:
#         return False
    
# game_on=True
# row1 = [' ',' ',' ']
# while game_on:
#     display(row1)
#     position=position_choice()
#     row1=replacement_choice(row1,position)
#     display(row1)
#     game_on=gameon_choice()
# ////////////////////////////////////////////////////////////////
# def display_board(board):
#     print(board[7]+'|'+board[8]+'|'+board[9])
#     print(board[4]+'|'+board[5]+'|'+board[6])
#     print(board[1]+'|'+board[2]+'|'+board[3])


# def position_choice():
#     choice = 'sajjad'
#     while choice not in ['1','2','3','4','5','6','7','8','9']:
#         choice = input("Pick a position (1-9): ")
#         if choice not in ['1','2','3','4','5','6','7','8','9']:
#             print("Sorry,invalid chois! please pick a numebr of range ")
#     return int(choice)

# def player_input(list,position):
#     user_placement = 'ss'
#     while user_placement not in ['X','O']:
#         user_placement=input("Please choose 'X' or 'O': ")
#         if user_placement not in ['X','O']:
#             print('Sorry,your choice is not correct.please try again')
#     list[position] = user_placement
#     return list

# def gameon_choice():
#     choice = 'sajjad'
#     while choice not in ['Y','N']:
#         choice = input("Keep playing?: ")
#         if choice not in ['Y','N']:
#             print("Sorry,invalid chois! ")

#     if choice=="Y":
#         return True
#     else:
#         return False
    
# game_on=True
# test_board=[' ']*10 
# while game_on:
#     display_board(test_board)
#     position=position_choice()
#     print(position)
#     print(len(test_board))
#     test_board=player_input(test_board,position)
#     display_board(test_board)
#     game_on=gameon_choice()
# ////////////////////////////////////////////////////////////////////////////////
    

# def display_board(board):
#     print(board[7]+'|'+board[8]+'|'+board[9])
#     print(board[4]+'|'+board[5]+'|'+board[6])
#     print(board[1]+'|'+board[2]+'|'+board[3])

# def player_input():
#     marker=''
#     while marker!='X' and marker!='O':
#         marker=input('player1: Choose X or O: ').upper()

#     if marker=='X':
#         return('X','O')
#     else:
#         return('O','X')


# def place_marker(board,marker,position):
#     board[position]=marker

    
# def win_check(board,mark):
#     return((board[1]==mark and board[2]==mark and board[3]==mark)or
#            (board[4]==mark and board[5]==mark and board[6]==mark)or
#            (board[7]==mark and board[8]==mark and board[9]==mark)or
#            (board[1]==mark and board[4]==mark and board[7]==mark)or
#            (board[2]==mark and board[5]==mark and board[8]==mark)or
#            (board[9]==mark and board[6]==mark and board[3]==mark)or
#            (board[1]==mark and board[5]==mark and board[9]==mark)or
#            (board[5]==mark and board[7]==mark and board[3]==mark))

# import random
# def choose_first():
#     flip=random.randint(0,1)
#     if flip==0:
#         return 'player1'
#     else:
#         return 'player2'
    
# def space_check(board,position):
#     return board[position]==' '

# def full_board_check(board):
#     for i in range(1,10):
#         if space_check(board,i):
#             return False
        
#     return True

# def player_choice(board):
#     position=0
#     while position not in [1,2,3,4,5,6,7,8,9] or not space_check(board,position):
#         position=int(input('Choose a position: (1-9)'))
#     return position

# def replay():
#     choice=input("Play again? Enter yes or no: ") 
#     return choice=='yes'


# print('Welcome to Tic Tac Toe')
# while True:
#     the_board=[' ']*10
#     player1_marker,player2_marker=player_input()

#     turn=choose_first()
#     print(f'{turn} will go first')
#     play_game=input('Ready to play? y or n ?')
#     if play_game== 'y':
#         game_on=True
#     else:
#         game_on=False
    
#     while game_on:
#         if turn== 'player1':
#             display_board(the_board)
#             print('player1s turn')
#             position=player_choice(the_board)
#             place_marker(the_board,player1_marker,position)
#             if win_check(the_board,player1_marker):
#                 display_board(the_board)
#                 print('Player1 has won!')
#                 game_on=False
#             else:
#                 if full_board_check(the_board):
#                     display_board(the_board)
#                     print('Tie game!')
#                     break
#                 else:
#                     turn='player2'

#         else:
#             display_board(the_board)
#             print('player2s turn')
#             position=player_choice(the_board)
#             place_marker(the_board,player2_marker,position)
#             if win_check(the_board,player2_marker):
#                 display_board(the_board)
#                 print('Player2 has won!')
#                 game_on=False
#             else:
#                 if full_board_check(the_board):
#                     display_board(the_board)
#                     print('Tie game!')
#                     break
#                 else:
#                     turn='player1'

#     if not replay():
#         break

#[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[[]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]]

# class Dog():
#     def __init__(self,breed,name,spots):
#         self.breed=breed
#         self.name=name
#         self.spots=spots
    
#     def bark(self,number):
#         print(f'woooofff!!! My name is {self.name} and the number is {number}')

# my_dog=Dog('pudel','fenddy',True)
# print(type(my_dog))
# print(type(my_dog.breed),type(my_dog.name),type(my_dog.spots))
# my_dog.bark(7)

# class Circle():
#     pi=3.14
#     def __init__(self,radious) -> None:
#         self.radius=radious
#         self.area= self.pi *(radious**2)
#     def get_cricumfrence(self):
#         print(self.radius*self.pi*2)

# my_circle=Circle(5)
# my_circle.get_cricumfrence()
# print(my_circle.area)

# class Anmial():
#     def __init__(self) -> None:
#         print("Animal Created")
#     def who_am_i(self):
#         print("I am an animal")
#     def eat(self):
#         print("I am eating")

# class Dog(Anmial):
#     def __init__(self) -> None:
#         Anmial.__init__(self)
#         print("Dog Created")
#     def eat(self):
#         print("I am dog and eating")
#     def bark(self):
#         print("Wooofff!!!")

# my_dog=Dog()
# my_dog.who_am_i()
# my_dog.eat()

# class Anmial():
#     def __init__(self,name) -> None:
#         self.name=name
    
#     def speak(self):
#         raise NotImplementedError("subclass must implement this abstract method")
    
# class Dog(Anmial):
#     def speak(self):
#         return self.name + ' says woofff'
    
# class Cat(Anmial):
#     def speak(self):
#         return self.name + ' says meow'
    
# fido=Dog("fidow")
# pishi=Cat("pishi parkingi")
# print(fido.speak()+" and "+
# pishi.speak())



# class Book():
#     def __init__(self,title,author,pages) -> None:
#         self.title=title
#         self.author=author
#         self.pages=pages
#     def __str__(self) -> str:
#         return f"{self.title} by {self.author}"
#     def __len__(self):
#         return self.pages
#     def __del__(self):
#         print("A book object has been deleted")
    
# b=Book('the Gumbler','dastayofsky',217)
# print(b,len(b))
# del b



# class Line():
#     def __init__(self,coor1,coor2) -> None:
#         self.coor1=coor1
#         self.coor2=coor2
    
#     def distance(self):
#         return ((self.coor2[0]-self.coor1[0])**2 + (self.coor2[1]-self.coor1[1])**2)**0.5
    
#     def sloop(self):
#         return (self.coor2[1]-self.coor1[1])/(self.coor2[0]-self.coor1[0])
    
# coor=(3,2)
# coor3=(8,10)
# li=Line(coor,coor3)
# print(li.distance(),li.sloop())

# class Cylinder():
#     pi=3.14
#     def __init__(self,hight,radious) -> None:
#         self.hight=hight
#         self.radious=radious

#     def volum(self):
#         return self.hight*self.pi*self.radious**2 

#     def surface_area(self):
#         return 2*self.pi*self.radious*self.hight +(2*self.pi*self.radious**2)
    
# c=Cylinder(2,3)
# print(c.volum(),c.surface_area())

# '''
# this module to doing better everythings
# '''

# class Account():
#     '''
#     this class show and calculate person's account
#     '''
#     def __init__(self,owner,balance):
#         self.owner=owner
#         self.balance=balance
#     def deposit(self,add):
#         '''
#         this func deposit money in person's account
#         '''
#         self.balance += add
#         print('Deposit Accepted')

#     def withdrawal(self,reduce):
#         '''
#         this func withdrawal money in person's account if it balance more than it withdrawal
#         '''
#         if self.balance < reduce:
#             print('funds Unavailabe')
#         else:
#             self.balance -= reduce
#             print('Withdrwal Accepted')
#     def __str__(self) -> str:
#         return f'Account owner: {self.owner} \nAccoent balance: ${self.balance}'

# acct1=Account('Sajjad',220)
# print(acct1)
# acct1.deposit(100)
# print(acct1)
# acct1.withdrawal(321)
# acct1.withdrawal(220)
# print(acct1)

# def ask():
#     while True:
#         try:
#             x = int(input('Please give me a number: '))
#         except:
#             print('an error occurred! Please try again!')
#             continue
#         else:
#             break
#     print(f'Thank you.the number squared is {x**2}')
# ask()


# aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa

# import random
# suits=('Hearts','Spades','Diamonds','Clubs')
# ranks=('tow','three','four','five','six','seven','eight','nine','ten','jack','queen','king','ace')
# values={'tow':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,'jack':11,'queen':12,'king':13,'ace':14}
# class Card:
#     def __init__(self,suit,rank) -> None:
#         self.suit=suit
#         self.rank=rank
#         self.value=values[rank.lower()]
#     def __str__(self) -> str:
#         return f'{self.rank} of {self.suit}'

# class Deck:
#     def __init__(self) -> None:
#         self.all_cards=[]
#         for suit in suits:
#             for rank in ranks:
#                 created_card=Card(suit,rank)
#                 self.all_cards.append(created_card)
#     def shuffle(self):
#         random.shuffle(self.all_cards)
#     def deal_one(self):
#         return self.all_cards.pop()

# class Player:
#     def __init__(self,name) -> None:
#         self.name=name
#         self.all_cards=[]
#     def remove_one(self):
#         return self.all_cards.pop(0)
#     def add_cards(self,new_cards):
#         if type(new_cards)==type([]):
#             self.all_cards.extend(new_cards)
#         else:
#             self.all_cards.append(new_cards)
#     def __str__(self) -> str:
#         return f'{self.name} has {len(self.all_cards)} cards'

# # Game Setup
# player_one=Player('one')
# player_tow=Player('tow')
# new_deck=Deck()
# new_deck.shuffle()
# for x in range(26):
#     player_one.add_cards(new_deck.deal_one())
#     player_tow.add_cards(new_deck.deal_one())

# game_on = True
# # while game_on
# round_num=0
# while game_on:
#     round_num+=1
#     print(f'Round {round_num}')
#     if len(player_one.all_cards)==0:
#         print('Player One,out of cards! Player Tow wins!')
#         game_on=False
#         break
#     if len(player_tow.all_cards)==0:
#         print('Player Tow,out of cards! Player One wins!')
#         game_on=False
#         break

#     player_one_cards=[]
#     player_one_cards.append(player_one.remove_one())
#     player_tow_cards=[]
#     player_tow_cards.append(player_tow.remove_one())

#     at_war=True
#     while at_war:
#         if player_one_cards[-1].value > player_tow_cards[-1].value:
#             player_one.add_cards(player_one_cards)
#             player_one.add_cards(player_tow_cards)
#             at_war=False
#         elif player_one_cards[-1].value<player_tow_cards[-1].value:
#             player_tow.add_cards(player_one_cards)
#             player_tow.add_cards(player_tow_cards)
#             at_war=False
#         else:
#             print('WAR!')
#             if len(player_one.all_cards)<5:
#                 print("player one can't continue.because it doesen't have enough cards")
#                 print("player tow wins!")
#                 game_on=False
#                 break
#             elif len(player_tow.all_cards)<5:
#                 print("player tow can't continue.because it doesen't have enough cards")
#                 print("player one wins!")
#                 game_on=False
#                 break
#             else:
#                 for i in range(5):
#                     player_one_cards.append(player_one.remove_one())
#                     player_tow_cards.append(player_tow.remove_one())

# aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
# import random
# suits=('Hearts','Spades','Diamonds','Clubs')
# ranks=('tow','three','four','five','six','seven','eight','nine','ten','jack','queen','king','ace')
# values={'tow':2,'three':3,'four':4,'five':5,'six':6,'seven':7,'eight':8,'nine':9,'ten':10,'jack':10,'queen':10,'king':10,'ace':11}
# playing=True
# class Card:
#     def __init__(self,suit,rank) -> None:
#         self.suit=suit
#         self.rank=rank
#     def __str__(self) -> str:
#         return f'{self.rank} of {self.suit}'
# class Deck:
#     def __init__(self) -> None:
#         self.deck=[]
#         for suit in suits:
#             for rank in ranks:
#                 self.deck.append(Card(suit,rank))
#     def __str__(self) -> str:
#         deck_comp=''
#         for card in self.deck:
#             deck_comp += '\n' + card.__str__()
#         return "The deck has: "+ deck_comp
#     def shuffle(self):
#         random.shuffle(self.deck)
#     def deal_one(self):
#         single_card= self.deck.pop()
#         return single_card

# class Hand:
#     def __init__(self) -> None:
#         self.cards=[]
#         self.value=0
#         self.aces=0
#     def add_card(self,card):
#         self.cards.append(card)
#         self.value += values[card.rank.lower()]
#         if card.rank.lower()== 'ace':
#             self.aces += 1
#     def adjust_for_ace(self):
#         while self.value>21 and self.aces: #(self.aces>0)
#             self.value -= 10
#             self.aces -= 1


# class Chips:
#     def __init__(self,total=100) -> None:
#         self.total=total
#         self.bet=0
#     def win_bet(self):
#         self.total+=self.bet
#     def lose_bet(self):
#         self.total-=self.bet
    

# def take_bet(chips):
#     while True:
#         try:
#             chips.bet=int(input("How many chips would you like to bet? "))
#         except:
#             print("Sorry please provide an integer")
#         else:
#             if chips.bet>chips.total:
#                 print(f'Sorry, you do not have enough chips!, you have: {chips.total}')
#             else:
#                 break
        
# def hit(deck,hand):
#     single_card= deck.deal_one()
#     hand.add_card(single_card)
#     hand.adjust_for_ace()

# def hit_or_stand(deck,hand):
#     global playing
#     while True:
#         x=input('Hit or Stand? Enter h or s ')
#         if x[0].lower()=='h':
#             hit(deck,hand)
#         elif x[0].lower()=='s':
#             print("Player Stands,Dealer's turn ")
#             playing=False
#         else:
#             print("Sorry,I did not undrestand that,please enter h or s again ")
#             continue
#         break

# def show_some(player,dealer):
#     print("\nDealer's Hand: ")
#     print("First card hidden!")
#     print(dealer.cards[1])
#     print("\nPlayer's Hand: ",*player.cards,sep='\n')

# def show_all(player,dealer):
#     print("\nDealer's Hand: ",*dealer.cards,sep='\n')
#     print(f"Value of Dealer's hand is: {dealer.value}")
#     print("\nPlayer's Hand: ",*player.cards,sep='\n')
#     print(f"Value of Player's hand is: {player.value}")

# def player_busts(player,dealer,chips):
#     print("Bust Player!")
#     chips.lose_bet()
# def player_wins(player,dealer,chips):
#     print("Player Wins!")
#     chips.win_bet()
# def dealer_busts(player,dealer,chips):
#     print("Bust Dealer!")
#     chips.win_bet()
# def dealer_wins(player,dealer,chips):
#     print("Dealer Wins!")
#     chips.lose_bet()
# def push(player,dealer):
#     print("Dealer and Player tie! Push")



# while True:
#     print("Welcome to blackjack")
#     deck=Deck()
#     deck.shuffle()
#     player_hand=Hand()
#     player_hand.add_card(deck.deal_one())
#     player_hand.add_card(deck.deal_one())
#     dealer_hand=Hand()
#     dealer_hand.add_card(deck.deal_one())
#     dealer_hand.add_card(deck.deal_one())
#     player_chips=Chips()
#     take_bet(player_chips)
#     show_some(player_hand,dealer_hand)
#     while playing:
#         hit_or_stand(deck,player_hand)
#         show_some(player_hand,dealer_hand)
#         if player_hand.value>21:
#             player_busts(player_hand,dealer_hand,player_chips)
#             break

#     if player_hand.value<=21:
#         while dealer_hand.value<player_hand.value:
#             hit(deck,dealer_hand)
#         show_all(player_hand,dealer_hand)
#         if dealer_hand.value>21:
#             dealer_busts(player_hand,dealer_hand,player_chips)
#         elif dealer_hand.value>player_hand.value:
#             dealer_wins(player_hand,dealer_hand,player_chips)
#         elif dealer_hand.value<player_hand.value:
#             player_wins(player_hand,dealer_hand,player_chips)
#         else:
#             push(player_hand,dealer_hand)
#     print(f"\nplayer total chips are at: {player_chips.total}")
#     new_game=input("Would you like to play another hand? y or n ")
#     if new_game[0].lower()=='y':
#         playing=True
#         continue
#     else:
#         print("thank you for playing")
#         break


# aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
# class Book:
#     def __init__(self,title,author) -> None:
#         self.title=title
#         self.author=author
#         self.is_borrowed=False
#     def borrow(self):
#         if not self.is_borrowed:
#             self.is_borrowed=True
#             print(f'{self.title} borrowed successfully.')
#         else:
#             print(f'{self.title} is already borrowed.')
#     def return_book(self):
#         if self.is_borrowed:
#             self.is_borrowed=False
#             print(f'{self.title} returned successfuly.')
#         else:
#             print(f'{self.title} was not borrowed.')
#     def display_info(self):
#         if self.is_borrowed==False:
#             print(f'Book info:\ntiltle: {self.title}\nauthor: {self.author}\nstatus: Available')
#         else:
#             print(f'Book info:\ntiltle: {self.title}\nauthor: {self.author}\nstatus: Borrowed')

# class Member:
#     def __init__(self,name,id) -> None:
#         self.name=name
#         self.member_id=id
#         self.lended=[]
#     def borrow_book(self,book):
#         if not book.is_borrowed:
#             book.borrow()
#             self.lended.append(book)
#             print(f"{self.name} borowed {book.title}")
#         else:
#             print(f"{book.title} is not available")
#     def return_book(self,book):
#         if book in self.lended:
#             book.return_book()
#             self.lended.remove(book)
#             print(f"{self.name} returned {book.title}")
#         else:
#             print(f"{self.name} does not have this book.")
#     def show_book(self):
#         if len(self.lended)==0:
#             print(f"{self.name} has no borrowed books.")
#         else:
#             print(f"{self.name}'s books: ",*[book.title for book in self.lended],sep='\n')

# class Library:
#     def __init__(self) -> None:
#         self.books =[]
#         self.members=[]
#     def add_book(self,book):
#         if type(book)==type([]):
#             self.books.extend(book)
#             print("Books added: ",*[book.title for book in book],sep='\n')

#         else:
#             self.books.append(book)
#             print(f"Book added: {book.title}")
#     def add_member(self,member):
#         if type(member)==type([]):
#             self.members.extend(member)
#             print("Members added: ",*[member.name for member in member],sep='\n')
#         else:
#             self.members.append(member)
#             print(f"Member added: {member.name}")
#     # def add_book(self,*book):
#     #         self.books.extend(book)
#     #         print(f"Book added: ",*[x.title for x in book],sep='\n')
#     # def add_member(self,*member):
#     #         self.members.extend(member)
#     #         print(f"Member added: ",*[member.name for member in member],sep='\n')
#     def show_available_books(self):
#         available_books=[book for book in self.books if not book.is_borrowed]
#         if len(available_books)==0:
#             print("No available books.")
#         else:
#             print("Available books: ",*[book.title for book in available_books],sep='\n')


    

# book1=Book("clean code","robert martin")
# book2= Book("night white","dastayofskey")
# member= Member("sajjad",4)
# member2=Member("asghar",2)

# # member.borrow_book(book1)
# # member.borrow_book(book2)
# # member2.borrow_book(book1)
# # member.show_book()
# # member.return_book(book1)
# # member2.return_book(book2)
# # member.show_book()
# # member2.show_book()
# my_library=Library()
# my_library.add_book([book1,book2])
# # my_library.add_book(book1,book2)
# # my_library.add_book(book2)
# my_library.add_member([member,member2])
# # my_library.add_member(member,member2)
# # my_library.add_member(member2)
# member2.borrow_book(book1)
# my_library.show_available_books()

# book1=Book("clean code","robert martin")
# book1.display_info()
# book1.borrow()
# book1.display_info()
# book1.return_book()
# book1.display_info()

#""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""""
# class Product:
#     def __init__(self,name,price,stock) -> None:
#         self.name=name
#         self.price=price
#         self.stock=stock
#     def decrease_stock(self,quantity):
#         self.stock -= quantity
#     def increase_stock(self,quantity):
#         self.stock += quantity
#     def __str__(self) -> str:
#         return f"The product is {self.name} and its price is ${self.price} and the stock quantity is {self.stock}"
# class Cart:
#     def __init__(self) -> None:
#         self.list_of_products=[]
#         self.total_price=0
#     def add_product(self,product,quantity):
#         if product.stock >= quantity:
#             self.list_of_products.append({"product":product,"quantity":quantity})
#             print(f"{product.name} added x{quantity}")
#         else:
#             print(f"Sorry this product doesn't enough stock. its stock is {product.stock} but you want to {quantity}")
#     def remove_product(self,product):
#         for item in self.list_of_products:
#             if item["product"] == product:
#                 self.list_of_products.remove(item)
#                 print(f"{product.name} has been deleted from your card")
#                 return
#         print(f"{product.name} not found in cart")
#     def show_card(self):
#         if len(self.list_of_products)==0:
#             print("Cart is empty")
#         else:
#             print("Cart:")
#             for item in self.list_of_products:
#                 product=item["product"]
#                 quantity=item["quantity"]
#                 price =product.price*quantity
#                 self.total_price+= price
#                 print(f"{product.name} x{quantity} = ${price}")
#             print(f"Total: ${self.total_price}")

# class User:
#     def __init__(self,username,wallet) -> None:
#         self.username=username
#         self.wallet=wallet
#         self.cart=Cart()
#     def charge_wallet(self,amount):
#         self.wallet += amount
#         print(f"wallet successfully recharged. your wallet balance is: ${self.wallet}")
#     def buy(self):
#         if self.cart.total_price == 0:
#             print("Cart is empty")
#             return
#         if self.wallet >= self.cart.total_price:
#             print(f"your wallet balance is: {self.wallet}")
#             self.wallet -= self.cart.total_price
#             for item in self.cart.list_of_products:
#                 product=item["product"]
#                 quantity=item["quantity"]
#                 product.stock -= quantity
#             print(f"Purchase successfull!\nyour wallet balance is: ${self.wallet}")
#         else:
#             print("your wallet balance is not enough.please charge your wallet")

# a= Product('a',400,4)
# c=Product('b',220,6)
# d=User("sajjad",500)
# d.cart.add_product(a,1)
# d.cart.show_card()
# d.buy()
# print(a.stock)
# # b.add_product(c,3)
# # b.show_card()

# 222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Hotel Reservation System
# class Room:
#     def __init__(self,room_number,capacity,price) -> None:
#         self.room_number=room_number
#         self.capacity=capacity
#         self.price=price
#         self.is_reserved = False
#     def reserve(self):
#         if not self.is_reserved:
#             self.is_reserved=True
#             print(f"the room has been successfully reserved.")
#         else:
#             print("the room has already been reserved.")
#     def free_room(self):
#         if self.is_reserved:
#             self.is_reserved=False
#             print("the room has been successfully freed.")
#         else:
#             print("the room has been already freed.")
#     def __str__(self) -> str:
#         return f"Capacity of room {self.room_number} is {self.capacity} people and its price is ${self.price} for every night. "
# class Reservation:
#     def __init__(self,customer,room,nights) -> None:
#         self.customer=customer
#         self.room=room
#         self.nights=nights
#         self.total_price=room.price*nights
#     def show_details(self):
#         print(f"room number {self.room.room_number} was successfully reserved by {self.customer.name} for {self.nights} nights.\nTotal: ${self.total_price}")
# class Customer:
#     def __init__(self,name,wallet) -> None:
#         self.name=name
#         self.wallet=wallet
#         self.list_of_reserves=[]
#     def charge_wallet(self):
#         amount=int(input("Please enter the amount you want to top up: "))
#         self.wallet+=amount
#         print(f"your wallet has been successfully charged.\nyour wallet balance is: ${self.wallet}")
#     def reserve_room(self,room,nights):
#         if room.is_reserved:
#             print("room is already reserved")
#             return
#         total=room.price*nights
#         if self.wallet>= total:
#             self.wallet -= total
#             room.reserve()
#             reservation=Reservation(self,room,nights)
#             self.list_of_reserves.append(reservation)
#             print(f"room number {room.room_number} was successfully reserved by {self.name} for {nights} nights.\nRemaining wallet: ${self.wallet}")
#         else:
#             print(f"Your wallet doesn't have enough balance to make a reservation.plaease charge your wallet.")
#     def cancel_reservation(self,room):
#         if len(self.list_of_reserves)==0:
#             print("list of reserves is empty")
#         else:
#             for item in self.list_of_reserves:
#                 if room ==item["room"]:
#                     self.list_of_reserves.remove(item)
#                     print(f"The reservation for room {room.room_number} was successfully canceled by {self.name}")
#                     return
#             print(f"room {room.room_number} not found in list of reserves")
#     def show_reservation(self):
#         if len(self.list_of_reserves)==0:
#             print("list of reserves is empty")
#         else:
#             print(f"{self.name} Reservations: ")
#             for reservation in self.list_of_reserves:
#                 print(f"room {reservation.room.room_number} for {reservation.nights} nights \nTotal: ${reservation.total_price}")

# class Hotel:
#     def __init__(self,name) -> None:
#         self.name=name
#         self.list_of_rooms=[]
#         self.list_of_reservetions=[]
#     def add_room(self,room):
#         self.list_of_rooms.append(room)
#         print(f"Room added: {room.room_number}")
#     def show_available_rooms(self):
#         available_rooms=[room for room in self.list_of_rooms if not room.is_reserved]
#         if len(available_rooms)==0:
#             print("Not available rooms.")
#         else:
#             print("Available rooms: ")
#             for room in available_rooms:
#                 print(room)
#     def find_room(self,room_number):
#         for room in self.list_of_rooms:
#             if room.room_number==room_number:
#                 return room
#         return None
    
# hotel=Hotel("daryakenar")
# best=Room(101,3,100)
# hotel.add_room(best)
# customer=Customer('sajjad',400)
# hotel.show_available_rooms()
# # customer.charge_wallet()
# customer.reserve_room(best,2)
# customer.show_reservation()
# hotel.show_available_rooms()

# # best.reserve()
# # best.free_room()
# # print(best)
# 22222222222222222222222222222222222222222222222222222222222222222222222222222
# inheritance project
# class Vehicle:
#     count=0
#     def __init__(self,brand,speed,fuel) -> None:
#         if speed<0:
#             raise ValueError("Speed cannot be negative")
#         if fuel<0:
#             raise ValueError("fuel cannot be negative")
#         self.brand=brand
#         self.speed=speed
#         self.fuel=fuel
#         Vehicle.count+=1
#     @staticmethod
#     def km_to_miles(km):
#         miles = km*0.621
#         print(miles)
#     def move(self):
#         print("Vehicle is moving")
#     def refuel(self):
#         amount=int(input("Please enter the amount you want to refuel: "))
#         self.fuel+=amount
#     def __str__(self) -> str:
#         return f"the vehicle of {self.brand} brand and its speed is {self.speed} km/h" 
# class Car(Vehicle):
#     def __init__(self, brand, speed, fuel,doors) -> None:
#         super().__init__(brand, speed, fuel)
#         if doors<0:
#             raise ValueError("doors must be at least 2")
#         self.doors=doors
#     def move(self):
#         print("Car is driving")
#     def drive(self,km):
#         fule_consumption= km *2
#         if fule_consumption<=self.fuel:
#             self.fuel-=fule_consumption
#             print(f"Car drove {km} km\nRemaining fuel: {self.fuel}")
#         else:
#             print("not enough fuel")

#     def __str__(self) -> str:
#         return f"The Car of {self.brand} brand and its speed is {self.speed} km/h and it has a {self.doors} doors"
# class Plane(Vehicle):
#     def __init__(self, brand, speed, fuel,max_altitude) -> None:
#         super().__init__(brand, speed, fuel)
#         if max_altitude<0:
#             raise ValueError("Altitude cannot be negative")
#         self.max_altitude=max_altitude
#     def move(self):
#         print("Plane is flying")
#     def fly(self,km):
#         fule_consumption= km *10
#         if fule_consumption<=self.fuel:
#             self.fuel-=fule_consumption
#             print(f"Plane flew {km} km\nRemaining fuel: {self.fuel}")
#         else:
#             print("not enough fuel")
#     def __str__(self) -> str:
#         return f"The Plane of {self.brand} brand and its speed is {self.speed} km/h and it can fly up to {self.max_altitude} meters high"
# class Boat(Vehicle):
#     def __init__(self, brand, speed, fuel,boat_type) -> None:
#         super().__init__(brand, speed, fuel)
#         self.boat_type=boat_type
#     def move(self):
#         print("Boat is sailing")
#     def __str__(self) -> str:
#         return f"The Boat of {self.brand} brand and its speed is {self.speed} km/h and its type is {self.boat_type}"
# car=Car("BMW",240,60,4)
# car.drive(10)
# plane=Plane("Boeing",900,5000,12000)
# plane.fly(100)
# boat=Boat("fabregas",300,160,"Cargo")
# Vehicle.km_to_miles(10)
# print(Vehicle.count)
# vehicles=[car,plane,boat]
#  for i in vehicles:
#     print(i)
#     i.move()
# 222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# BankAccount project
# from datetime import datetime
# class Transaction:
#     def __init__(self,transaction_type,amount) -> None:
#         self.transaction_type=transaction_type
#         self.amount=amount
#         self.date=datetime.now()
#     def __str__(self) -> str:
#         return f"{self.transaction_type} | ${self.amount} | {self.date.strftime('%Y-%m-%d %H:%M:%S')}"
# class BankAccount:
#     number_of_accounts=0
#     def __init__(self,owner,balance,account_number) -> None:
#         if balance<0:
#             raise ValueError("your balance cannot be negative")
#         self.owner=owner
#         self.balance=balance
#         self.account_number=account_number
#         self.transactions=[]
#         BankAccount.number_of_accounts+=1
#     @staticmethod
#     def is_valid_amount(amount):
#         return amount>0
#     def deposit(self,amount):
#         if not self.is_valid_amount(amount):
#             raise ValueError("amount cannot be negative")
#         self.balance+=amount
#         transaction=Transaction("Deposit",amount)
#         self.transactions.append(transaction)
#         print(f"deposit successful.\nyour balance is: ${self.balance}")
#     def withdrawal(self,amount):
#         if not self.is_valid_amount(amount):
#             raise ValueError("amount cannot be negative")
#         if self.balance>=amount:
#             self.balance-=amount
#             transaction=Transaction("Withdrew",amount)
#             self.transactions.append(transaction)
#             print(f"withdrawal successful.\nyour balance is: ${self.balance}")
#         else:
#             print("insufficient balance")
#     def show_balance(self):
#         print(f"Your Balance is : ${self.balance}")
#     def transfer(self,other_account,amount):
#         if not self.is_valid_amount(amount):
#             raise ValueError("amount cannot be negative")
#         if other_account.account_number==self.account_number:
#             raise ValueError("you don't transfer own account")
#         if amount<=self.balance:
#             other_account.balance+=amount
#             self.balance-=amount
#             transaction=Transaction("Transfer",amount)
#             self.transactions.append(transaction)
#             print("transfer successful.")
#         else:
#             print("insufficient balance in the sender's account.")
#     def show_transactions(self):
#         if len(self.transactions)==0:
#             print("no transactions")
#         else:
#             print(f"{self.owner} Transactions: ",*[transaction.__str__() for transaction in self.transactions],sep='\n')
#     def __str__(self) -> str:
#         return f"{self.owner} - Balance: ${self.balance}"
# class SavingsAccount(BankAccount):
#     def __init__(self, owner, balance, account_number,interest_rate) -> None:
#         super().__init__(owner, balance, account_number)
#         if interest_rate<=0:
#             raise ValueError("interest cannot be negative.")
#         self.interest_rate=interest_rate
#     def add_interest(self):
#         interest=self.balance*self.interest_rate/100
#         self.balance+=interest
#         transaction=Transaction("Interest Added",interest)
#         self.transactions.append(transaction)
#         print(f"interest add your accoun balance: ${interest}.\nYour balance is: ${self.balance}")
# class CurrentAccount(BankAccount):
#     def __init__(self, owner, balance, account_number,overdraft_limit) -> None:
#         super().__init__(owner, balance, account_number)
#         self.overdraft_limit=overdraft_limit
#     def withdrawal(self,amount):
#         if self.balance-amount>= -self.overdraft_limit:
#             self.balance-=amount
#             transaction=Transaction("Withdrew",amount)
#             self.transactions.append(transaction)
#             print(f"withdrawal successful.\nyour balance is: ${self.balance}")
#         else:
#             print("Limit exceeded")
            
# acc1=SavingsAccount("ali",1000,"A101",10)
# acc2=CurrentAccount("sara",500,"B202",1000)
# acc1.deposit(500)
# acc1.withdrawal(200)
# acc1.transfer(acc2,300)
# acc1.add_interest()
# acc1.show_transactions()
# acc2.withdrawal(1200)
# acc2.show_balance()
# print(BankAccount.number_of_accounts)
# print(acc1)
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# E-Commerce System
# class Product:
#     count_of_products=0
#     def __init__(self,name,price,stock) -> None:
#         self.name=name
#         self.price=price
#         self.stock=stock
#         Product.count_of_products+=1
#     @staticmethod
#     def is_valid_price(value):
#         if value<0:
#             raise ValueError("price cannot be negative")
#     @property
#     def price(self):
#         return self._price
#     @price.setter
#     def price(self,value):
#         if value<0:
#             print("Price cannot be negative")
#         else:
#             self._price=value
#     @property
#     def stock(self):
#         return self._stock 
#     @stock.setter
#     def stock(self,value):
#         if value<0:
#             print("stock cannot be negative")
#         else:
#             self._stock=value
#     def __str__(self) -> str:
#         return f"{self.name} | Price: ${self.price} | Stock: {self.stock}"
# class Cart:
#     def __init__(self) -> None:
#         self.products=[]
#     def add_product(self,product):
#             self.products.append(product)
#             print(f"{product.name} added to cart")
#     def remove_product(self,product):
#             if product in self.products:
#                 self.products.remove(product)
#                 print(f"{product.name} has been deleted from your card")
#             else:
#                 print(f"{product.name} not found in cart")
#     def show_cart(self):
#         if len(self.products)==0:
#             print("Cart is empty")
#         else:
#             print("Cart Products:")
#             for product in self.products:
#                 print(product)
#     def calculate_total(self):
#         total_price=0
#         for item in self.products:
#             total_price+=item.price
#         # print(f"Total: ${total_price}")
#         return total_price
#     def apply_discount(self,persent):
#         total=self.calculate_total()
#         return total-total*(persent/100)
# class User:
#     def __init__(self,username,wallet) -> None:
#         self.username=username
#         self.wallet=wallet
#         self.cart=Cart()
#     def charge_wallet(self,amount):
#         self.wallet += amount
#         print(f"wallet successfully recharged. your wallet balance is: ${self.wallet}")
#     def buy(self):
#         total_with_discount=self.cart.apply_discount(int(input("do you have discount?please enter here: ")))
#         total=self.cart.calculate_total()
#         print(f"Price: ${total}\nDiscount : ${total-total_with_discount}")
#         if len(self.cart.products)== 0:
#             print("Cart is empty")
#             return
#         for product in self.cart.products:
#             if product.stock<=0:
#                 print(f"{product.name} is out of stock")
#             if total_with_discount==total and self.wallet>=total :
#                 self.wallet -= total
#                 product.stock-=1
#                 print(f"Total_price is: ${total}\nPurchase successfull!\nRemaining wallet balance is: ${self.wallet}")
#             elif total_with_discount<=total and self.wallet>=total_with_discount:
#                 self.wallet-=total_with_discount
#                 product.stock-=1
#                 print(f"Total_price is: ${total_with_discount}\nPurchase successfull!\nRemaining wallet balance is: ${self.wallet}")
#             elif total_with_discount==0:
#                 product.stock-=1
#                 print(f"Total_price is: ${0}\nPurchase successfull!\nRemaining wallet balance is: ${self.wallet}")
#             else:
#                 print("your wallet balance is not enough.please charge your wallet")
# p1=Product("laptop",2000,5)
# p2=Product("Mouse",100,10)
# user1=User("ali",2000)
# user1.cart.add_product(p1)
# # user1.cart.add_product(p2)
# user1.buy()
# # user1.cart.remove_product(p1)
# # user1.buy()
# print(p2.stock)
# cart=Cart()
# cart.add_product(p1)
# cart.add_product(p2)
# cart.calculate_total()
# cart.show_cart()
# cart.remove_product(p1)
# cart.calculate_total()
# cart.show_cart()
#2222222222222222222222222222222222222222222222222222222222222222222222222222222
#Practice Builder Design
# class Pizza:
#     def __init__(self) -> None:
#         self.size=None
#         self.cheese=False
#         self.olive=False
#     def __str__(self) -> str:
#         return f"Size: {self.size}\nCheese: {self.cheese}\nOlive: {self.olive}"
# class PizzaBuilder:
#     def __init__(self) -> None:
#         self.pizza=Pizza()
#     def set_size(self,size):
#         self.pizza.size=size
#         return self
#     def add_cheese(self):
#         self.pizza.cheese=True
#         return self
#     def add_olive(self):
#         self.pizza.olive=True
#         return self
#     def build(self):
#         return self.pizza
# pizza=(PizzaBuilder()
#        .set_size(32)
#        .add_cheese()
#        .add_olive()
#        .build())
# print(pizza)
# class House:
#     def __init__(self) -> None:
#         self.floors=None
#         self.garage=False
#         self.pool=False
#         self.garden=False
#         self.wifi=False
#     def __str__(self) -> str:
#         return f"the House Info:\nFloors: {self.floors}\nGarage: {self.garage}\nPool: {self.pool}\nGarden: {self.garden}\nWifi: {self.wifi}"
# class HouseBuilder:
#     def __init__(self) -> None:
#         self.house=House()
#     def set_floors(self,floor):
#         self.house.floors=floor
#         return self
#     def set_garage(self):
#         self.house.garage=True
#         return self
#     def set_pool(self):
#         self.house.pool=True
#         return self
#     def set_garden(self):
#         self.house.garden=True
#         return self
#     def set_wifi(self):
#         self.house.wifi=True
#         return self
#     def build(self):
#         if self.house.floors==None:
#             raise ValueError("Floor count is required")
#         else:
#             return self.house
# house=HouseBuilder()\
# .set_floors(2)\
# .set_garage()\
# .set_pool()\
# .set_garden()\
# .set_wifi()\
# .build()
# print(house)
# """"""builder with inheritance
# class Character:
#     def __init__(self) -> None:
#         self.name=None
#         self.health=None
#         self.attack=None
#         self.armor=None
#         self.weapon=None
#     def __str__(self) -> str:
#         return f"Character info:\nname: {self.name}\nhealth: {self.health}\nattack: {self.attack}\narmor: {self.armor}\nweapon: {self.weapon}"
# class CharacterBuilder:
#     def __init__(self) -> None:
#         self.character=Character()
#     def set_name(self,name):
#         self.character.name=name
#         return self
#     def set_health(self,health):
#         self.character.health=health
#         return self
#     def set_attack(self,attack):
#         self.character.attack=attack
#         return self
#     def set_armor(self,armor):
#         self.character.armor=armor
#         return self
#     def set_weapon(self,weapon):
#         self.character.weapon=weapon
#         return self
#     def build(self):
#         return self.character
# class WarriorBuilder(CharacterBuilder):
#     def __init__(self) -> None:
#         super().__init__()
#         self.character.health=200
#         self.character.attack=50
#         self.character.armor=100
#         self.character.weapon="Sword"
# class ArcherBuilder(CharacterBuilder):
#     def __init__(self) -> None:
#         super().__init__()
#         self.character.health=100
#         self.character.attack=80
#         self.character.armor=30
#         self.character.weapon="Bow"
# warrior=WarriorBuilder()\
# .set_name("Thor")\
# .build()
# archer=ArcherBuilder()\
# .set_name("Robin")\
# .build()
# c=CharacterBuilder()\
# .set_name("akbar")\
# .set_weapon("klash")\
# .build()
# print(warrior,archer,c)
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Factory Method Design
# class EmailNotification:
#     def send(self):
#         print("Sending Email") 
# class SMSNotification:
#     def send(self):
#         print("Sending SMS")
# class PushNotification:
#     def send(self):
#         print("Sending Push Notification")
# class NotificationFactory:
#     @staticmethod
#     def created_notification(notification_type):
#         if notification_type.lower() == "email":
#             return EmailNotification()
#         elif notification_type.lower()=="sms":
#             return SMSNotification()
#         elif notification_type.lower()=="push":
#             return PushNotification()
#         else:
#             raise ValueError("unknown notification type")
# notification=NotificationFactory.created_notification("Email")
# notification.send()

# class CreditCardPayment:
#     def pay(self,amount):
#         print(f"{amount}$ payment was made by credit card")
# class CashPayment:
#     def pay(self,amount):
#         print(f"{amount}$ payment was made by cash")
# class CryptoPayment:
#     def pay(self,amount):
#         print(f"{amount}$ payment was made by crypto")
# class PaymentFactory:
#     payments={"creditcard":CreditCardPayment,"cash":CashPayment,"crypto":CryptoPayment}
#     @staticmethod
#     def create_payment(payment_type):
#         payment_class=PaymentFactory.payments.get(payment_type.lower())
#         if payment_class is None:
#             raise ValueError("unknown payment type")
#         return payment_class()
# payment=PaymentFactory.create_payment("crypto")
# payment.pay(300)

# 2222222222222222222222222222222222222222222222222222222222222222222222
# practice abstract factory Design
# class Weapon:
#     def use(self):
#         pass
# class Armor:
#     def wear(self):
#         pass
# # 
# class Sword(Weapon):
#     def use(self):
#         print("Using Sword")
# class HeavyArmor(Armor):
#     def wear(self):
#         print("Wearing Heavy Armor")
# #
# class Bow(Weapon):
#     def use(self):
#         print("Using Bow")
# class LightArmor(Armor):
#     def wear(self):
#         print("Wearing Light Armor") 
# # 
# class MageStaff(Weapon):
#     def use(self):
#         print("using Mage Staff")
# class MageRobe(Armor):
#     def wear(self):
#         print("Wearing Mage Robe")
# #
# class CharacterFactory:
#     def create_weapon(self):
#         pass
#     def create_armor(self):
#         pass
# # 
# class WarriorFactory(CharacterFactory):
#     def create_weapon(self):
#         return Sword()
#     def create_armor(self):
#         return HeavyArmor()
# class ArcherFactory(CharacterFactory):
#     def create_weapon(self):
#         return Bow()
#     def create_armor(self):
#         return LightArmor()
# class MageFactory(CharacterFactory):
#     def create_weapon(self):
#         return MageStaff()
#     def create_armor(self):
#         return MageRobe()
    

# # factory=WarriorFactory() 
# # factory=ArcherFactory()
# factory=MageFactory()
# weapon=factory.create_weapon()
# armor=factory.create_armor()
# weapon.use()
# armor.wear()
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222
# practice combine builder,factory method,abstract factory
# class Character:
#     def __init__(self) -> None:
#         self.name=None
#         self.hp=None
#         self.attack=None
#         self.weapon=None
#     def __str__(self) -> str:
#         return f"Character info:\nName: {self.name}\nHP: {self.hp}\nAttack: {self.attack}\nWeapon: {self.weapon}"
# # abstract method
# class Weapon:
#     def __str__(self) -> str:
#         return self.__class__.__name__
# class Sword(Weapon):
#     pass
# class Staff(Weapon):
#     pass
# class WeaponFactory:
#     def create_weapon(self):
#         pass
# class WarriorWeaponFactory(WeaponFactory):
#     def create_weapon(self):
#         return Sword()
# class MageWeaponFactory(WeaponFactory):
#     def create_weapon(self):
#         return Staff()
# # builder method
# class CharacterBuilder:
#     def __init__(self) -> None:
#         self.character=Character()
#     def set_name(self,name):
#         self.character.name=name
#         return self
#     def set_hp(self,hp):
#         self.character.hp=hp
#         return self
#     def set_attack(self,attack):
#         self.character.attack=attack
#         return self
#     def set_weapon(self,weapon):
#         self.character.weapon=weapon
#         return self
#     def build(self):
#         return self.character
# class WarriorBuilder(CharacterBuilder):
#     def __init__(self) -> None:
#         super().__init__()
#         weapon=WarriorWeaponFactory().create_weapon()
#         self.character.hp=200
#         self.character.attack=100
#         self.character.weapon=weapon
# class MageBuilder(CharacterBuilder):
#     def __init__(self) -> None:
#         super().__init__()
#         weapon=MageWeaponFactory().create_weapon()
#         self.character.hp=210
#         self.character.attack=150
#         self.character.weapon=weapon
# # factory method
# class CharacterFactory:
#     charactres={"warrior":WarriorBuilder,"mage":MageBuilder}
#     @staticmethod
#     def create(character_type,name):
#         character_class=CharacterFactory.charactres.get(character_type.lower())
#         if character_class is None:
#             raise ValueError("unknown payment type")
#         return character_class()\
#         .set_name(name)\
#         .build()
# # test logic
# warrior= CharacterFactory.create("warrior","ali")
# print(warrior)
# print("-"*30)
# mage= CharacterFactory.create("mage","reza")
# print(mage)
# s=Sword()
# print(s.__class__)
# print(s.__class__.__name__)
# 22222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# practice prototype Design
# import copy
# class Enemy:
#     def __init__(self,name,hp,attack,skills,inventory) -> None:
#         self.name=name
#         self.hp=hp
#         self.attack=attack
#         self.skills=skills
#         self.inventory=inventory
#     def __str__(self) -> str:
#         return f"Name: {self.name}\nHP: {self.hp}\nAttack: {self.attack}\nSkills: {self.skills}\nInventory: {self.inventory}"
#     def clone(self):
#         return copy.deepcopy(self)
    
# dragon=Enemy("Dragon",500,100,["Fireball"],["Gold"])
# ice_dragon=dragon.clone()
# ice_dragon.name="Ice Dragon"
# ice_dragon.skills.append("Ice Blast")
# ice_dragon.inventory.append("Ice Crystal")
# dark_dragon=dragon.clone()
# dark_dragon.name="Drak Dragon"
# dark_dragon.skills.append("Shadow Flame")
# print(dragon.skills,'\n',dragon.inventory)
# print(ice_dragon.skills,'\n',ice_dragon.inventory)
# print(dark_dragon.skills,'\n',dark_dragon.inventory)
# print(dragon,'\n',ice_dragon,'\n',dark_dragon)

# # prototype factory
# import copy
# class Enemy:
#     def __init__(self,name,hp,attack,skills=None) -> None:
#         self.name=name
#         self.hp=hp
#         self.attack=attack
#         self.skills=skills
#     def __str__(self) -> str:
#         return f"Name: {self.name} (HP: {self.hp}, Attack: {self.attack} , Skills: {self.skills})"
#     def clone(self):
#         return copy.deepcopy(self)
# class EnemyFactory:
#     prototypes={"dragon":Enemy("Dragon",500,100,["Fireball"]),"goblin":Enemy("Goblin",100,20,["Knife Attack"]),"orc":Enemy("Orc",250,50)}
#     @classmethod
#     def create_enemy(cls,enemy_type):
#         prototype=cls.prototypes.get(enemy_type.lower())
#         if prototype is None:
#             raise ValueError("Unknown enemy")
#         return prototype.clone()
    
# dragon1=EnemyFactory.create_enemy("dragon")
# dragon2=EnemyFactory.create_enemy("dragon")
# dragon2.name="Ice Dragon"
# dragon2.hp=600
# dragon2.skills.append("Ice Blast")
# print(dragon1,dragon2)
# 222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Singleton Design
# class Singleton:
#     _instance=None
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance=super(Singleton,cls).__new__(cls)
#             cls._instance.value=0
#         return cls._instance
# a=Singleton()
# b=Singleton()
# a.value=22
# print(b.value)
# print(a==b)

# class Logger:
#     _instance=None
#     def __new__(cls):
#        if cls._instance is None:
#            cls._instance=super(Logger,cls).__new__(cls)
#            cls._instance.logs=[]
#        return cls._instance
#     def log(self,message):
#         self.logs.append(message)
#         print(f"Log: {message}")
# log1=Logger()
# log2=Logger()
# log1.log("started")
# log2.log("finished")
# print(log1.logs,log2.logs,log2==log1,sep="\n")

# class Cache:
#     _instance=None
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance=super(Cache,cls).__new__(cls)
#             cls._instance._data={}
#         return cls._instance
#     def set(self,key,value):
#         self._data[key]=value
#     def get(self,key):
#         return self._data.get(key,None)
# cache1=Cache()
# cache2=Cache()
# cache1.set("user","sara")
# cache2.set("city","tehran")
# print(cache1.get("city"),cache2.get("user"),cache2==cache1,sep="\n")

# class GameSettings:
#     _instance=None
#     def __new__(cls):
#         if cls._instance is None:
#             cls._instance=super().__new__(cls)
#             cls._instance.volume=50
#             cls._instance.difficulty="Normal"
#         return cls._instance
#     def show_setting(self):
#         print(f"Volume: {self.volume}\nDifficulty: {self.difficulty}")
# s1=GameSettings()
# s2=GameSettings()
# s1.volume=89
# print(s2.volume,s1 is s2,sep="\n")
# s1.show_setting()
# s2.show_setting()

# # Practice monostate
# class AppConfig:
#     _shared_state={}
#     def __init__(self) -> None:
#         self.__dict__=self._shared_state
#         if not self._shared_state:
#             self.theme="Dark"
#             self.language="en"
#             self.version="v1.0"
#     def show(self):
#         print(f"Theme: {self.theme}\nLanguage: {self.language}\nVersion: {self.version}")
# c1=AppConfig()
# c2=AppConfig()
# c1.theme="light"
# c1.version="2.0"
# c2.show()
# print(c1 is c2)

# # Practice singleton decoration
# def singleton(cls):
#     instances={}
#     def get_instance(*args,**kwargs):
#         if cls not in instances:
#             instances[cls]=cls(*args,**kwargs)
#         return instances[cls]
#     return get_instance
# @singleton
# class Logger:
#     def __init__(self) -> None:
#         self.logs=[]
#         print("User Login")
#     def log(self,message):
#         self.logs.append(message)
#         print(f"Log: {message}")
# log1=Logger()
# log2=Logger()
# log1.log("started")
# log2.log("finished")
# print(log1.logs,log2.logs,log2==log1,sep="\n")

# # practice singleton metaclass
# class UpperCaseMeta(type):
#     def __new__(cls,name,bases,attrs):
#         new_attrs={}
#         for key,value in attrs.items():
#             if key.startswith("__"):
#                 new_attrs[key]=value
#             else:
#                 new_attrs[key.upper()]=value
#         return super().__new__(cls,name,bases,new_attrs)
# class User(metaclass=UpperCaseMeta):
#     name= "ali"
#     age= "20"
#     job="developer"
# print(User.NAME,User.AGE,User.JOB,sep="\n")
# print(User.name,User.job,User.age,sep="\n")

# 2222222222222222222222222222222222222222222222222222222222222222222222222
# # practice Adapter Design
# # Adapter without caching
# class OldBookApi:
#     def get_book_title(self):
#         print("Loading Book...")
#         return "Python Design Patterns"
# class BookAdapter:
#     def __init__(self,book_api) -> None:
#         self.book_api=book_api
#     def get_title(self):
#         return self.book_api.get_book_title()
# c=OldBookApi()
# adapter=BookAdapter(c)
# print(adapter.get_title())

# # Adapter with caching
# class OldBookApi:
#     def get_book_title(self):
#         print("Loading Book...")
#         return "Python Design Patterns"
# class BookAdapter:
#     def __init__(self,book_api) -> None:
#         self.book_api=book_api
#         self.cache=None
#     def get_title(self):
#         if self.cache is None:
#             self.cache=self.book_api.get_book_title()
#         return self.cache
# c=OldBookApi()
# adapter=BookAdapter(c)
# print(adapter.get_title())
# print(adapter.get_title())
# print(adapter.get_title())

# 2222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Bridge Design
# from abc import ABC,abstractmethod
# class Sender(ABC):
#     @abstractmethod
#     def send(self,message):
#         pass

# class EmailSender(Sender):
#     def send(self, message):
#         print(f"Email: {message}")
# class SmsSender(Sender):
#     def send(self, message):
#         print(f"SMS: {message}")
# class TelegramSender(Sender):
#     def send(self, message):
#         print(f"Telegram: {message}")

# class Notification:
#     def __init__(self,sender) -> None:
#         self.sender=sender
# class AlertNotification(Notification):
#     def notify(self):
#         print(f"{self.__class__.__name__}")
#         self.sender.send("System Alert!")

# class PromotionNotification(Notification):
#     def notify(self):
#         print(f"{self.__class__.__name__}")
#         self.sender.send("50% Discount!")

# alert=AlertNotification(EmailSender())
# promotion=PromotionNotification(TelegramSender())
# alert.notify()
# promotion.notify()
# 22222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice composite design
# from abc import ABC,abstractmethod
# class Employee(ABC):
#     @abstractmethod
#     def show_details(self,level=0):
#         pass
# class Developer(Employee):
#     def __init__(self,name) -> None:
#         self.name=name
#     def show_details(self,level=0):
#         print(" "*level+f"Developer: {self.name}")
#     def __repr__(self) -> str:
#         return f"Developer: {self.name}"
# class Designer(Employee):
#     def __init__(self,name) -> None:
#         self.name=name
#     def show_details(self,level=0):
#         print(" "*level+f"Designer: {self.name}")
#     def __repr__(self) -> str:
#         return f"Designer: {self.name}"
# class Manager(Employee):
#     def __init__(self,name) -> None:
#         self.name=name
#     def show_details(self, level=0):
#         print(" "*level+f"Manager: {self.name}")
#     def __repr__(self) -> str:
#         return f"Manager: {self.name}"
# class Team(Employee):
#     def __init__(self,name) -> None:
#         self.name=name
#         self.members=[]
#     def add(self,employee):
#         self.members.append(employee)
#     def show_details(self,level=0):
#         print(" "*level+f"Team: {self.name}")
#         for employee in self.members:
#             employee.show_details(level+1)
#     def __repr__(self) -> str:
#         return f"{self.members}"
# dev1=Developer("Ali")
# dev2=Developer("Reza")
# designer=Designer("Sara")
# manager=Manager("Sajjad")
# backend=Team("Backend")
# backend.add(dev1)
# backend.add(dev2)
# company=Team("company")
# company.add(manager)
# company.add(backend)
# company.add(designer)
# print(company.members)
# backend.show_details()
# company.show_details()
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# # Decorator Design
# from abc import ABC, abstractmethod
# class Coffee:
#     @abstractmethod
#     def cost(self):
#         pass
#     @abstractmethod
#     def name(self):
#         pass
# class SimpleCoffee(Coffee):
#     def cost(self):
#         return 5
#     def name(self):
#         return self.__class__.__name__
# class CoffeeDecorator(Coffee):
#     def __init__(self,coffee):
#         self.coffee = coffee
#     def cost(self):
#         return self.coffee.cost()
#     def name(self):
#         return self.coffee.name()
# class Milk(CoffeeDecorator):
#     def cost(self):
#         return super().cost() +2
#     def name(self):
#         return super().name() + "+"+ self.__class__.__name__
# class Sugar(CoffeeDecorator):
#     def cost(self):
#         return super().cost() +1
#     def name(self):
#         return super().name() + "+" + self.__class__.__name__
# class Cream(CoffeeDecorator):
#     def cost(self):
#         return super().cost() +3
#     def name(self):
#         return super().name() + "+" + self.__class__.__name__
# coffee = SimpleCoffee()
# coffee = Milk(coffee)
# coffee = Sugar(coffee)
# coffee = Cream(coffee)
# print(coffee.cost(), coffee.name())
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Facade Design
# class EmailValidator:
#     def validate(self):
#         print("Validating Email Address")
# class SMTPServer:
#     def send(self):
#         print("Sending Email Address")
# class Logger:
#     def log(self):
#         print("Logging Email Address")
# class EmailFacade:
#     def __init__(self):
#         self.smtp = SMTPServer()
#         self.logger = Logger()
#         self.email_validator = EmailValidator()
#     def send_email(self):
#         self.email_validator.validate()
#         self.smtp.send()
#         self.logger.log()
# email=EmailFacade()
# email.send_email()


# class EmailValidator:
#     def validate(self,email):
#         return "@gmail.com" in email
# class BlackListService:
#     def __init__(self):
#         self.blocked_emails = ["block@gmail.com"]
#     def is_blocked(self,email):
#         return email in self.blocked_emails
# class SMTPServer:
#     def send(self,email,message):
#         if email == "reza@gmail.com":
#             raise Exception("SMTP server is broken")
#         print(f"email sent to {email}")
# class Logger:
#     def log(self,message):
#         print(f"logging {message}")
# class EmailFacade:
#     def __init__(self):
#         self.smtp = SMTPServer()
#         self.logger = Logger()
#         self.email_validator = EmailValidator()
#         self.blacklist = BlackListService()
#     def send_email(self,email,message):
#         if not self.email_validator.validate(email):
#             print("Email is not valid")
#             return
#         if self.blacklist.is_blocked(email):
#             print("Email is blocked")
#             return
#         try:
#             self.smtp.send(email,message)
#             self.logger.log("email sent successfully")
#         except Exception as e:
#             print("Email sending failed",e)
#             self.logger.log(f"Error sending email: {e}")
#     def send_bulk_email(self,emails,message):
#         report={"sent":0,"invalid":0,"blocked":0,"failed":0}
#         for email in emails:
#             if not self.email_validator.validate(email):
#                 report["invalid"]+=1
#                 continue
#             if self.blacklist.is_blocked(email):
#                 report["blocked"]+=1
#                 continue
#             try:
#                 self.smtp.send(email,message)
#                 report["sent"]+=1
#             except Exception:
#                 report["failed"]+=1
#         return report
# email=EmailFacade()
# email.send_email("ali@gmail.com","Hello")
# email.send_email("reza@gmail.com","Hello")
# email.send_email("block@gmail.com","Hello")
# emails=["ali@gmail.com","reza@gmail.com","block@gmail.com","sl;d[,"]
# result=email.send_bulk_email(emails,"Hello")
# print(result)
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Flyweight Design
# class CharacterType:
#     def __init__(self,name,weapon):
#         self.name = name
#         self.weapon = weapon
# class Character:
#     def __init__(self,x,y,character_type):
#         self.x = x
#         self.y = y
#         self.character_type = character_type
# char=CharacterType("barbarian","Sword")
# soldier1=Character(10,20,char)
# soldier2=Character(12,30,char)
# print(soldier2.character_type is soldier1.character_type)

# class CharacterType:
#     def __init__(self,name,weapon):
#         self.name = name
#         self.weapon = weapon
# class CharacterFactory:
#     _types = {}
#     @classmethod
#     def get(cls, name,weapon):
#         key = (name,weapon)
#         if key not in cls._types:
#             cls._types[key]=CharacterType(name,weapon)
#         return cls._types[key]
#
#
# soldier1=CharacterFactory.get("soldier","Sword")
# soldier2=CharacterFactory.get("soldier","Sword")
# archer=CharacterFactory.get("archer","bow")
# print(len(CharacterFactory._types))

# import random
# class CharacterType:
#     def __init__(self,name,weapon):
#         self.name = name
#         self.weapon = weapon
# class CharacterFactory:
#     _types = {}
#     @classmethod
#     def get(cls, name,weapon):
#         key = (name,weapon)
#         if key not in cls._types:
#             cls._types[key]=CharacterType(name,weapon)
#         return cls._types[key]
# class Character:
#     def __init__(self,x,y,character_type):
#         self.x = x
#         self.y = y
#         self.character_type = character_type
# characters = []
# for x in range(10000):
#     soldier_type = random.choice([("Archer","Bow"),("Knight","Sword"),("Mage","Staff")])
#     character_type = CharacterFactory.get(soldier_type[0],soldier_type[1])
#     character = Character(random.randint(0,100),random.randint(0,100),character_type)
#     characters.append(character)
#
# print("Character: ",len(characters))
# print("Character_types: ",len(CharacterFactory._types))
# print(len(CharacterFactory._types))
# 22222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Proxy Design
# from abc import ABC, abstractmethod
# class Downloader(ABC):
#     @abstractmethod
#     def download(self):
#         pass
# class FileDownloader(Downloader):
#     def download(self,):
#         print("Downloading...")
# class Proxy:
#     def __init__(self,is_premium):
#         self.is_premium = is_premium
#         self.downloader = FileDownloader()
#     def download(self):
#         if self.is_premium:
#             self.downloader.download()
#         else:
#             print("Premium required")
#
# proxy = Proxy(False)
# proxy.download()
# print("-"*20)
# proxy = Proxy(True)
# proxy.download()

# from time import sleep
# class Video:
#     def __init__(self,filename):
#         print("Loading 4k video...")
#         sleep(3)
#         self.filename = filename
#     def play(self):
#         print(f"Playing {self.filename}")
# class VideoProxy:
#     def __init__(self,filename):
#         self.filename = filename
#         self.video = None
#     def play(self):
#         if self.video is None:
#             self.video = Video(self.filename)
#         self.video.play()
#
#
# video = VideoProxy("test.mp4")
# print("Program started")
# sleep(2)
# video.play()
# print("-"*80)
# video.play()
# 22222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Strategy
# from abc import ABC,abstractmethod
# class MessageStrategy(ABC):
#     @abstractmethod
#     def send(self,message):
#         pass
#
# class EmailSender(MessageStrategy):
#     def send(self, message):
#         print(f"Email: {message}")
# class SmsSender(MessageStrategy):
#     def send(self, message):
#         print(f"SMS: {message}")
# class TelegramSender(MessageStrategy):
#     def send(self, message):
#         print(f"Telegram: {message}")
#
# class MessageSender:
#     def __init__(self,strategy) -> None:
#         self.strategy = strategy
#     def send(self,message):
#         self.strategy.send(message)
#
# sender = MessageSender(EmailSender())
# sender.strategy.send('Hello')
# sender.strategy = SmsSender()
# sender.strategy.send('Hello')
# sender.strategy = TelegramSender()
# sender.strategy.send('Hello')
#2222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Observer
# from abc import ABC, abstractmethod
# class Subscriber(ABC):
#     @abstractmethod
#     def update(self,video):
#         pass
#
# class UserSubscriber(Subscriber):
#     def __init__(self, name):
#         self.name = name
#     def update(self,video):
#         print(f"{self.name} got notified about {video}")
#
# class YoutubeChannel:
#     def __init__(self):
#         self.subscribers = []
#     def subscribe(self,subscriber):
#         self.subscribers.append(subscriber)
#     def unsubscribe(self,subscriber):
#         self.subscribers.remove(subscriber)
#     def notify(self,video):
#         for subscriber in self.subscribers:
#             subscriber.update(video)
#     def upload(self,video):
#         print(f"New video Uploaded: {video}")
#         self.notify(video)
# channel = YoutubeChannel()
# user1 = UserSubscriber("ali")
# user2 = UserSubscriber("sajjad")
# channel.subscribe(user1)
# channel.subscribe(user2)
# channel.upload("Python.mp4")
# channel.unsubscribe(user1)
# channel.upload("Pattern.mp4")
# channel.unsubscribe(user2)
# channel.upload("Python.mp3")

# class Display(ABC):
#     @abstractmethod
#     def update(self,temperature):
#         pass
# class Phone(Display):
#     def update(self,temperature):
#         print("Phone: Temperature is",temperature)
# class Tv(Display):
#     def update(self,temperature):
#         print("TV: Temperature is",temperature)
# class WeatherStation:
#     def __init__(self):
#         self.observers = []
#         self.temperature = None
#     def subscribe(self,observer):
#         self.observers.append(observer)
#     def unsubscribe(self,observer):
#         self.observers.remove(observer)
#     def notify(self):
#         for observer in self.observers:
#             observer.update(self.temperature)
#     def update(self,temperature):
#         self.temperature = temperature
#         print("\nTemperature change to: ",temperature)
#         self.notify()
# station_1 = WeatherStation()
# phone_1 = Phone()
# tv_1 = Tv()
# station_1.subscribe(phone_1)
# station_1.subscribe(tv_1)
# station_1.update(25)
# station_1.unsubscribe(phone_1)
# station_1.update(30)
# 222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Command
# from abc import ABC, abstractmethod
# class Tv:
#     def turn_on(self):
#         print("TV ON")
#     def turn_off(self):
#         print("TV OFF")
# class Command(ABC):
#     @abstractmethod
#     def execute(self):
#         pass
# class TurnOnCommand(Command):
#     def __init__(self, tv):
#         self.tv = tv
#     def execute(self):
#         self.tv.turn_on()
# class TurnOffCommand(Command):
#     def __init__(self, tv):
#         self.tv = tv
#     def execute(self):
#         self.tv.turn_off()
# class RemoteControl:
#     def submit(self, command):
#         command.execute()
# tv=Tv()
# remote = RemoteControl()
# on_command = TurnOnCommand(tv)
# off_command = TurnOffCommand(tv)
# remote.submit(on_command)
# remote.submit(off_command)

# class BankAccount:
#     def __init__(self):
#         self.balance = 0
#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposit amount: ", amount)
#         return self.balance
#     def withdraw(self, amount):
#         self.balance -= amount
#         print("Withdraw amount: ", amount)
#         return self.balance
# class Command(ABC):
#     @abstractmethod
#     def execute(self):
#         pass
# class DepositCommand(Command):
#     def __init__(self, account ,amount):
#         self.account = account
#         self.amount = amount
#         self.balance_after = None
#     def execute(self):
#         self.account.deposit(self.amount)
#         self.balance_after = self.account.balance
#     def __repr__(self):
#         return f"DepositCommand(amount={self.amount},balance={self.balance_after})"
# class WithdrawCommand(Command):
#     def __init__(self, account,amount):
#         self.account = account
#         self.amount = amount
#         self.balance_after = None
#     def execute(self):
#         self.account.withdraw(self.amount)
#         self.balance_after = self.account.balance
#     def __repr__(self):
#         return f"WithdrawCommand(amount={self.amount},balance={self.balance_after})"
# class BankApp:
#     def __init__(self):
#         self.history = []
#     def execute(self,command):
#         command.execute()
#         self.history.append(command)
#     def show_history(self):
#         print(self.history)
# account1 = BankAccount()
# app1 = BankApp()
# app1.execute(DepositCommand(account1,100))
# app1.execute(WithdrawCommand(account1,50))
# app1.execute(DepositCommand(account1,200))
# app1.show_history()
# 222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice State
# from abc import ABC, abstractmethod
# class MusicState(ABC):
#     @abstractmethod
#     def press_button(self,player):
#         pass
#     @abstractmethod
#     def unlock(self,player):
#         pass
# class StoppedState(MusicState):
#     def press_button(self,player):
#         print("music started")
#         player.state = PlayingState()
#     def unlock(self,player):
#         print("Already unlocked")
# class PlayingState(MusicState):
#     def press_button(self,player):
#         print("music paused")
#         player.state = PausedState()
#     def unlock(self,player):
#         print("Already unlocked")
# class PausedState(MusicState):
#     def press_button(self,player):
#         print("music resumed")
#         player.state = PlayingState()
#     def unlock(self,player):
#         print("Already unlocked")
# class LockedState(MusicState):
#     def press_button(self,player):
#         print("Player is locked")
#     def unlock(self,player):
#         print("player unlocked")
#         player.state = StoppedState()
# class Music:
#     def __init__(self):
#         self.state = StoppedState()
#     def press_button(self):
#         self.state.press_button(self)
#     def lock(self):
#         print("player locked")
#         self.state = LockedState()
#     def unlock(self):
#         self.state.unlock(self)
# player = Music()
# player.press_button()
# player.lock()
# player.press_button()
# player.unlock()
# player.press_button()
# player.press_button()
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Template
# from abc import ABC, abstractmethod
# class Drink(ABC):
#     def make(self):
#         self.boil_water()
#         self.add_main()
#         self.pour()
#     def boil_water(self):
#         print("Boiling Water")
#     @abstractmethod
#     def add_main(self):
#         pass
#     def pour(self):
#         print("Pouring into cup")
# class Tea(Drink):
#     def add_main(self):
#         print("Adding tea")
# class Coffee(Drink):
#     def add_main(self):
#         print("Adding coffee")
# tea = Tea()
# coffee = Coffee()
# tea.make()
# coffee.make()

# class Report(ABC):
#     def generate(self):
#         self.fetch_data()
#         self.format_data()
#         self.export_report()
#     def fetch_data(self):
#         print("Fetching data...")
#     @abstractmethod
#     def format_data(self):
#         pass
#     def export_report(self):
#         print("Exporting report...")
# class PdfReport(Report):
#     def format_data(self):
#         print("Formatting as Pdf ...")
# class ExcelReport(Report):
#     def format_data(self):
#         print("Formatting as Excel ...")
# pdf = PdfReport()
# pdf.generate()
# excel = ExcelReport()
# excel.generate()
# 222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Chain of Responsibility
# from abc import ABC, abstractmethod
# class Approver(ABC):
#     def __init__(self):
#         self.next_handler = None
#     def set_next(self,handler):
#         self.next_handler = handler
#     @abstractmethod
#     def approve(self,amount):
#         pass
# class Manager(Approver):
#     def approve(self,amount):
#         if amount <= 100:
#             print("Manager approved",amount)
#         elif self.next_handler:
#             self.next_handler.approve(amount)
# class Director(Approver):
#     def approve(self,amount):
#         if amount <= 1000:
#             print("Director approved",amount)
#         elif self.next_handler:
#             self.next_handler.approve(amount)
# class CEO(Approver):
#     def approve(self,amount):
#         if amount <= 10000:
#             print("CEO approved",amount)
#         else:
#             print("Request rejected")
#
# manager = Manager()
# director = Director()
# ceo = CEO()
# manager.set_next(director)
# director.set_next(ceo)
# manager.approve(50)
# manager.approve(500)
# manager.approve(5000)
# manager.approve(50000)


# class SupportHandler(ABC):
#     def __init__(self):
#         self.next_handler = None
#     def set_next(self,handler):
#         self.next_handler = handler
#     @abstractmethod
#     def handle(self,issue):
#         pass
# class Level1Support(SupportHandler):
#     def __init__(self):
#         super().__init__()
#         self.skills = ["password reset","change email"]
#     def handle(self,issue):
#         if issue in self.skills:
#             print("Level1 handle",issue)
#         elif self.next_handler:
#             self.next_handler.handle(issue)
#         else:
#             print("No one can handle this request")
# class Level2Support(SupportHandler):
#     def __init__(self):
#         super().__init__()
#         self.skills = ["database issue","api error"]
#     def handle(self,issue):
#         if issue in self.skills:
#             print("Level2 handle",issue)
#         elif self.next_handler:
#             self.next_handler.handle(issue)
#         else:
#             print("No one can handle this request")
# class Level3Support(SupportHandler):
#     def __init__(self):
#         super().__init__()
#         self.skills = ["server down","security issue"]
#     def handle(self,issue):
#         if issue in self.skills:
#             print("Level3 handle",issue)
#         elif self.next_handler:
#             self.next_handler.handle(issue)
#         else:
#             print("No one can handle this request")
# level1 = Level1Support()
# level2 = Level2Support()
# level3 = Level3Support()
# level1.set_next(level2)
# level2.set_next(level3)
# level1.handle("password reset")
# level1.handle("database issue")
# level1.handle("server down")
# level1.handle("sasas")
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# practice Mediator
# class ChatRoom:
#     def __init__(self):
#         self.users = []
#     def add_user(self, user):
#         self.users.append(user)
#     def send_message(self,sender,message):
#         for user in self.users:
#             if user != sender:
#                 user.receive(sender.name ,message)
# class User:
#     def __init__(self,name,chatroom):
#         self.name = name
#         self.chatroom = chatroom
#     def send(self,message):
#         self.chatroom.send_message(self,message)
#     def receive(self,sender,message):
#         print(f"{sender} said: {message}")
#
# room = ChatRoom()
# alice = User("Alice",room)
# bob = User("Bob",room)
# mate = User("Mate",room)
# room.add_user(alice)
# room.add_user(bob)
# room.add_user(mate)
# alice.send("Hello")
# bob.send("Hello")
# mate.send("Hello")

# class ControlTower:
#     def __init__(self):
#         self.current_plan = None
#     def request_landing(self,plane):
#         if self.current_plan is None:
#             self.current_plan = plane
#             print(f"Tower approved landing for {plane.name}")
#         else:
#             print(f"Tower reject for landing for {plane.name}")
#             print(f"Runway occupied by {self.current_plan.name}")
#     def plane_departed(self,plane):
#         if self.current_plan == plane:
#             print(f"{plane.name} has departed")
#             self.current_plan = None
#     def status(self):
#         if self.current_plan:
#             print(f"Runway occupied by {self.current_plan.name}")
#         else:
#             print(f"Runway is free")
# class Plane:
#     def __init__(self,name,tower):
#         self.name = name
#         self.tower = tower
#     def request_landing(self):
#         print(f"{self.name} requests landing")
#         self.tower.request_landing(self)
#     def take_off(self):
#         print(f"{self.name} takes off")
#         self.tower.plane_departed(self)
# tower = ControlTower()
# plane1 = Plane("PlaneA",tower)
# plane2 = Plane("PlaneB",tower)
# plane3 = Plane("PlaneC",tower)
# tower.status()
# plane1.request_landing()
# plane2.request_landing()
# plane3.request_landing()
# print("-"*20)
# tower.status()
# plane1.take_off()
# tower.status()
# plane2.request_landing()
# tower.status()

# class Light:
#     def turn_on(self):
#         print("Light Turn on")
#     def turn_off(self):
#         print("Light Turn off")
# class AirConditioner:
#     def turn_off(self):
#         print("Air conditioner Turn off")
#     def turn_on(self):
#         print("Air conditioner Turn on")
# class Door:
#     def __init__(self,controller):
#         self.controller = controller
#     def open(self):
#         print("Door opened")
#         self.controller.door_opened()
#     def close(self):
#         print("Door closed")
#         self.controller.door_closed()
# class HomeController:
#     def __init__(self,light,air_conditioner):
#         self.light = light
#         self.air_conditioner = air_conditioner
#     def door_opened(self):
#         self.light.turn_on()
#     def door_closed(self):
#         self.light.turn_off()
#     def temperature_changed(self,temperature):
#         if temperature > 30:
#             self.air_conditioner.turn_on()
#         elif temperature < 20:
#             self.air_conditioner.turn_off()
# light = Light()
# air_conditioner = AirConditioner()
# controller = HomeController(light,air_conditioner)
# door = Door(controller)
# door.open()
# print("="*20)
# door.close()
# print("="*20)
# controller.temperature_changed(35)
# print("="*20)
# controller.temperature_changed(19)
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Memento
# class PlayerMemento:
#     def __init__(self,health):
#         self.health = health
# class History:
#     def __init__(self):
#         self.undo_history = []
#         self.redo_history = []
#     def save(self,player):
#         self.undo_history.append(player.save())
#         self.redo_history.clear()
#     def undo(self,player):
#         if not self.undo_history:
#             print("No undo history")
#             return
#         current = player.save()
#         self.redo_history.append(current)
#         memento = self.undo_history.pop()
#         player.restore(memento)
#     def redo(self,player):
#         if not self.redo_history:
#             print("no redo history")
#             return
#         current = player.save()
#         self.undo_history.append(current)
#         memento = self.redo_history.pop()
#         player.restore(memento)
#
# class Player:
#     def __init__(self):
#         self.health = 100
#     def save(self):
#         return PlayerMemento(self.health)
#     def restore(self,memento):
#         self.health = memento.health
#
# player = Player()
# history = History()
# history.save(player)
# player.health = 50
# history.save(player)
# player.health = 10
# # print(player.health)
# history.undo(player)
# # print(player.health)
# history.undo(player)
# # print(player.health)
# history.redo(player)
# print(player.health)
# history.redo(player)
# print(player.health)
# history.redo(player)
# 2222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222
# Practice Iterator
# class BookIterator:
#     def __init__(self, books):
#         self.books = books
#         self.index = 0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index >= len(self.books):
#             raise StopIteration
#         book = self.books[self.index]
#         self.index += 1
#         return book
# class Library:
#     def __init__(self):
#         self.books = ["nazanin","The Death of Ivan llyich","The Alchemist"]
#     def __iter__(self):
#         return BookIterator(self.books)
# lib = Library()
# for book in lib:
#     print(book)

# class Employee:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#     def __repr__(self):
#         return f'{self.name} is {self.age} years old'
# class EmployeeIterator:
#     def __init__(self, employees):
#         self.employees = employees
#         self.index = 0
#     def __iter__(self):
#         return self
#     def __next__(self):
#         if self.index >= len(self.employees):
#             raise StopIteration
#         employee = self.employees[self.index]
#         self.index += 1
#         return employee
# class Company:
#     def __init__(self):
#         self.developers = []
#         self.designers = []
#     def add_developer(self, developer):
#         self.developers.append(developer)
#     def add_designer(self, designer):
#         self.designers.append(designer)
#     def __iter__(self):
#         all_employees = (self.developers + self.designers)
#         return EmployeeIterator(all_employees)
#
# company = Company()
# company.add_developer(Employee("John", 25))
# company.add_designer(Employee("Bob", 26))
# company.add_developer(Employee("Melina", 30))
# company.add_designer(Employee("Jane", 35))
# for employee in company:
#     print(employee)
# 222222222222222222222222222222222222222222222222222222222222222222222222222222222222222222

