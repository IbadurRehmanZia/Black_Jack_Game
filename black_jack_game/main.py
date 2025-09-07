import random
cards=["1","2","3","4","5","6","7","8","9","10","K","Q","J","A"]



def card_worth(card):
    
    
    kqj_cards=["K","Q","J"]
    if card in kqj_cards:
        card=10
    elif card == "A":
        card =1
    else:
        card=int(card)
    
    return card

def score_calc(cards):
    score=sum(card_worth(i) for i in cards)
    return score

def print_score(user_name,cards,score):
    
    if user_name=="u":
        return f"Your cards : {cards}  Your Score = {score}"
    else:
        
        return f"Computer's cards : ['{cards}']  Computer's Score = {score}"


user=[]
sys=[]

winner="n"

for i in range (2):
    user.append(random.choice(cards))
    sys.append(random.choice(cards))


user_score=score_calc(user)
print(print_score("u",user,user_score))
sys_score=score_calc(sys[0])
print(print_score("s",sys[0],sys_score))


winner=False

while winner==False:


    choice=input("Do you want to 'Hit' or 'Pass' (H / P): ").upper()

    
        
    if choice=="H":
        user.append(random.choice(cards))
        user_score=score_calc(user)
        sys_score=score_calc(sys)
        if user_score>21:
            print("You Loose !!!")
            print(f"Your Cards {user} :  your score = {user_score}")
            print(f"Computer's Cards {sys} :  computer's score = {sys_score}")
            winner=True
        else:

            print(f"Your Cards {user} :  your score = {user_score}")
            print(f"Computer's Cards [{sys[0]}] :  computer's score = {card_worth(sys[0])}")

    elif choice=="P":
        sys_score=score_calc(sys)
        
        
        while sys_score<17:
            sys.append(random.choice(cards))
            sys_score=score_calc(sys)
        if sys_score>21 :
            print("You Win !!")
            
        elif user_score>sys_score:
            print("You Win !!")

        elif user_score<sys_score:
            print("You Loose !!")
            
        else:
            print("Match Draw !!")

        print(f"Your Cards {user} :  your score = {user_score}")
        print(f"Computer's Cards {sys} :  computer's score = {sys_score}")
        winner=True
        
    
            


