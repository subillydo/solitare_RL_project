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
col = 2
face_up_num = np.max(np.where(tableau[col,:,2] == 1))
face_up_card = tableau[col,face_up_num] # array([1, 8, 1], dtype=int8)

add_card = np.array([2,7,1],dtype=np.int8)
if (add_card[0] + face_up_card[0])%2 != 0:  # 卡牌花色(第一項) 是否符合規則: 加起來是奇數或偶數
    if add_card[1] == face_up_card[1]-1:    # 卡牌數字(第二項) 為翻卡的數字減少一
        print('able to add card')

#----------