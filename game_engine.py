import numpy as np
import random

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
