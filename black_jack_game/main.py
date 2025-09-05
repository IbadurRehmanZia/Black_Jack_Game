import random
cards=["1","2","3","4","5","6","7","8","9","10","K","Q","J","A"]



def card_worth(card):
    
    
    kqj_cards=["K","Q","J"]
    if card in kqj_cards:
        card=10
    elif card == "A":
            card =11
    else:
        card=int(card)
    
    return card

def score_calc(cards):
    score=sum(card_worth(i) for i in cards)
    return score

user=[]
sys=[]

winner="n"

for i in range (2):
    user.append(random.choice(cards))
    sys.append(random.choice(cards))


user_score=score_calc(user)
print(f"Your Cards {user} :  your score = {user_score}")
sys_score=score_calc(sys)
print(f"Computer's Cards [{sys[0]}] :  computer's score = {card_worth(sys[0])}")

choice=input("Do you want to 'Hit' or 'Pass' (H / P)").upper()

if choice=="H":
    user.append(random.choice(cards))
    user_score=score_calc(user)
    print(f"Your Cards {user} :  your score = {user_score}")
    sys_score=score_calc(sys)
    print(f"Computer's Cards [{sys[0]}] :  computer's score = {card_worth(sys[0])}")

elif choice=="P":
    sys_score=score_calc(sys)
    while sys_score>17:
        
        sys.append(random.choice(cards))
        sys_score=score_calc(sys)
    


elif user_score > 21:
    print("You Loose")


