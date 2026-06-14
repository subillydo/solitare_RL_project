import numpy as np
import random

# -----卡牌區域建立與發牌
cards = np.full((4,13,3),-1)
for i in range(cards.shape[1]):
    cards[:, i, 1] = i
for i in range(cards.shape[0]):
    cards[i, :, 0] = i

deck = cards.reshape(-1, 3)
np.random.shuffle(deck)

tableau = np.full((7, 19, 3), 0, dtype=np.int8) #工作區
waste = np.full((3, 3), 0, dtype=np.int8) #棄牌區
stock = np.full((21, 3), 0, dtype=np.int8) #牌庫
foundation = np.full((4, 13, 3), 0, dtype=np.int8) #結算區

cardsum = 0
for i in range(7):
    for j in range(i+1):
        the_card = deck[cardsum].copy()
        if j == i:
            the_card[2] = 1
        tableau[i][j] = the_card
        cardsum += 1

for i in range(3):
    the_card = deck[cardsum].copy()
    the_card[2] = 1
    waste[i] = the_card
    cardsum += 1

for i in range(21):
    the_card = deck[cardsum].copy()
    # the_card[2] = 1
    stock[i] = the_card
    cardsum += 1

# ----------

# -----卡牌移動合法邏輯-----
# 合併程式4 (測試 add_card 限制翻開)
def FindCardPosi(target_card, place: str, NeedCood: bool):
    if place == 'T':
        match_mask = (tableau2 == target_card).all(axis=-1) # 之後改回 tableau2
        if np.any(match_mask) == True:
            print(str(target_card)+' is in tableau2')
            if NeedCood:
                cols, rows = np.where(match_mask) 
                return cols[0], rows[0]
            else:
                return np.any(match_mask)
        else:
            print(str(target_card)+' is not in tableau2')
            if NeedCood:
                return [],[]
            else:
                return np.any(match_mask)
    elif place == 'W':
        match_mask = (waste == target_card).all(axis=-1) 
        cood = np.where(match_mask) 
        # print('cood',cood)
        if np.any(match_mask) == True: 
            print(str(target_card)+' is in waste')
            if NeedCood:
                return cood[0]
            else:
                return np.any(match_mask)
        else:
            print(str(target_card)+' is not in waste')
            if NeedCood:
                return []
            else:
                return np.any(match_mask)
    
def DeleteCard(target_card,place: str):
    if place == 'T': 
        print('delete card in tableau')
        cardC, cardR = FindCardPosi(target_card,'T', True)
        tableau2[cardC][cardR] = np.array([-1,-1,-1], dtype=np.int8)
        print('target card:',target_card)
        # print('cardC:',cardC)
        # print('cardR:',cardR )
        # print('tableau2[cardC][cardR]:',tableau2[cardC][cardR])
    elif place == 'W':
        print('delete card in waste')
        cardcood = FindCardPosi(target_card,'W', True)
        waste[cardcood] = np.array([-1,-1,-1],dtype=np.int8)
        print('target card:',target_card)
        print('add card:',add_card)

# tableau2[0,0] = [2,4,1]
target_col = 3
add_card = waste[2].copy() #沒有copy會刪除
add_card = [2,3,-1]
end_place = "T"
start_place = "W"

if add_card[2] == 1:
    print('select face up card')
    if FindCardPosi(add_card, start_place, False):
        print('add_card is from '+ start_place)
        # ----- K卡移動 -----
        if add_card[1] == 12:
            print('is card k')
            if end_place == "T":
                print('to T')
                if not np.any(tableau2[target_col, :,2] == 1): # 某一堆為空
                    print('card k is match in T') 
                    DeleteCard(add_card,start_place) # ----- 刪除舊卡 -----
                    print('card k moved')
                    tableau2[target_col, 0] = add_card # ----- 新位置加卡 -----
                    print('add card k to T')
                else:
                    print('no space to place card k in T')
            elif end_place == "F":
                print('to F')
                if np.max(foundation[add_card[0],:,1]) == add_card[1]-1:
                    print('card k is match in F') 
                    DeleteCard(add_card,start_place) # ----- 刪除舊卡 -----
                    print('card K moved')
                    foundation[add_card[0],add_card[1]] = add_card # ----- 新位置加卡 -----
                    print('add card K to F')
                else:
                    print('card k num mismatch in F')
            else:
                print('end place error for card k')
        # ----- 非K卡移動 -----
        else:
            print('not card k')
            if end_place == "T":
                print('to T')
                face_up_num = np.max(np.where(tableau2[target_col,:,2] == 1))
                face_up_card = tableau2[target_col,face_up_num] # array([1, 8, 1], dtype=int8)
                print('face_up_card:',face_up_card)
                if (add_card[0] + face_up_card[0])%2 != 0:  # 卡牌花色(第一項) 是否符合規則: 加起來是奇數
                    if add_card[1] == face_up_card[1]-1:    # 卡牌數字(第二項) 為翻卡的數字減少一
                        print('card is match in T') 
                        # ----- 刪除舊卡 -----
                        DeleteCard(add_card,start_place)
                        print('card moved')
                        # ----- 新位置加卡 -----
                        tableau2[target_col, face_up_num+1] = add_card
                        print('add card to T')
                    else:
                        print('card num mismatch in T')  
                else:
                    print('card color mismatch in T')
            elif end_place == "F":
                print('to F')
                if np.max(foundation[add_card[0],:,1]) == add_card[1]-1:
                    print('card is match in F') 
                    # ----- 刪除舊卡 -----
                    DeleteCard(add_card,start_place)
                    print('card moved')
                    # ----- 新位置加卡 -----
                    foundation[add_card[0],add_card[1]] = add_card
                    print('add card to F')
                else:
                    print('card num mismatch in F')
            else:
                print('end place error for other card')
    else:
        print('add_card is not in start place')
elif add_card[2] == 0:
    print('unable to select face down card')
elif add_card[2] == -1:
    print('no card selected ')
else:
    print('card state is wrong')

#----------