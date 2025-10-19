import random
from itertools import permutations, product
import math
from collections import OrderedDict
import numpy as np

from scipy.special import binom, comb

def randomly_give_cards(amt_players: int, dist_list: list):#random cards
    dist_list.sort(key = lambda item: item[0])

    lst = ['a']*dist_list[0][1] + ['d']*dist_list[1][1] + ['h']*dist_list[2][1] + ['s']*dist_list[3][1]
    weights = [dist_list[0][1]/40/dist_list[0][1]]*dist_list[0][1] + [dist_list[1][1]/40/dist_list[1][1]]*dist_list[1][1] + [dist_list[2][1]/40/dist_list[2][1]]*dist_list[2][1] + [dist_list[3][1]/40/dist_list[3][1]]*dist_list[3][1]
    
    '''
    Can not do the following because sample has to be larger than population.
    lst = ['a','d','h','s']
    weights = [dist_list[0][1]/40, dist_list[1][1]/40, dist_list[2][1]/40, dist_list[3][1]/40]
    '''

    cards = []
    if amt_players == 4:
        cards = np.random.choice(lst, size=10, replace=False, p=weights)
    if amt_players == 5:
        cards = np.random.choice(lst, size=8, replace=False, p=weights)

    return sorted(cards)

def all_deck_permutations():#gets all possible deck distributions
    numbers = [12,10,10,8]
    cards = ['d','h','a','s']
    all_deck_permutations = []
    for card in list(permutations(cards)):
        all_deck_permutations.append([(card[0], numbers[0]), (card[1], numbers[1]), (card[2], numbers[2]), (card[3], numbers[3])])
    new_all_deck_permutations = []
    for lst in all_deck_permutations:
        new_all_deck_permutations.append(sorted(lst)) if sorted(lst) not in new_all_deck_permutations else None
    return new_all_deck_permutations

class Hand: #use when I get to information theory
    def __init__(self, cards: list):
        self.cards = cards
    
    def bid(self, bid_amount: int):
        pass

    def sell(self, sell_amount: int):
        pass

class AI:
    def __init__(self, amt_players: int, hand: Hand):
        self.hand = hand
        
        a_count = 0
        h_count = 0
        s_count = 0
        d_count = 0
        for card in self.hand:
            match card:
                case 'a':
                    a_count += 1
                case 'h':
                    h_count += 1
                case 's':
                    s_count += 1
                case 'd':
                    d_count += 1
        self.converted_hand = sorted([('d', d_count),('h', h_count),('s', s_count),('a', a_count)])

        self.amt_players = amt_players

        # self.all_deck_permutations = []
        # for card in list(permutations(cards)):
        #     self.all_deck_permutations.append([(card[0], numbers[0]), (card[1], numbers[1]), (card[2], numbers[2]), (card[3], numbers[3])])

        # numbers = [12,10,10,8]
        # cards = ['d','h','a','s']
        # self.deck = list(zip(random.sample(numbers, k=4), random.sample(cards, k=4)))
        
        '''
        print(self.all_deck_permutations) outputs a list of 24 elements (24 possibilities for deck starting hands)
        Computationally, this doesn't change anything. It just multiplies 2 for everything.
        '''
        # print(self.p_of_hand_given_distribution([('a', 10), ('d', 12), ('h', 10), ('s', 8)]))

    def p_of_hand_given_distribution(self, dist_list: list):
        if self.amt_players == 4:
            #for goal_suit_no_info function

            numer = 1
            denom = comb(40, 10)
            # print(comb(40, 10))
            # print(math.factorial(dist_list[0][1]))
            # print(dist_list[0][1])

            for i in range(len(self.converted_hand)):
                numer *= comb(dist_list[i][1], self.converted_hand[i][1])

            return float(round(numer/denom, 4))

        if self.amt_players == 5:
            numer = 1
            denom = comb(40, 8)
            # print(comb(40, 10))
            # print(math.factorial(dist_list[0][1]))
            # print(dist_list[0][1])

            for i in range(len(self.converted_hand)):
                numer *= comb(dist_list[i][1], self.converted_hand[i][1])

            return float(round(numer/denom, 4))

    def p_of_distribution_given_hand(self):
        '''
        to be implemented next; will be helpful for probability of goal suit AND color of goal suit.

        use probabilities to determine best actions for each color; sell/bid <= 5, >= 10.

        after this, start using information theory. (using what other people do)
        '''
        pass

    def identify_goal_suit(self, dist_list: list) -> str:
        dist_list.sort()
        for i in range(len(dist_list)):
            if dist_list[i][1] == 12:
                if i == 0:
                    return dist_list[3][0]
                if i == 1:
                    return dist_list[2][0]
                if i == 2:
                    return dist_list[1][0]
                if i == 3:
                    return dist_list[0][0]
                
    def identify_goal_color_given_dist(self, dist_list: list) -> str:
        dist_list.sort()
        for i in range(len(dist_list)):
            if dist_list[i][1] == 12:
                if dist_list[i][0] == "a" or dist_list[i][0] == "s":
                    return 'b'
                else:
                    return 'r'

    def color_interpreter(self, suit: str) -> str:
        if suit == "s" or suit == "a":
            return 'b'
        elif suit == "h" or suit == "d":
            return 'r'

    def color_guess(self, suits_guess_list: list) -> str:
        guess_list = suits_guess_list
        if len(guess_list) == 1:
            return self.color_interpreter(guess_list[0])
        if len(guess_list) == 2:
            if self.color_interpreter(guess_list[0]) == self.color_interpreter(guess_list[1]):
                return self.color_interpreter(guess_list[0])
            else:
                return self.color_interpreter(guess_list[random.randint(0,1)])
        if len(guess_list) == 3:
            b_count = 0
            r_count = 0
            for i in range(3):
                if self.color_interpreter(guess_list[i]) == 'b':
                    b_count += 1
                elif self.color_interpreter(guess_list[i]) == 'r':
                    r_count += 1
            if b_count > r_count:
                return 'b'
            else:
                return 'r'

    def goal_suit_no_info(self):
        if self.amt_players == 4:
            deck_permutations = all_deck_permutations()
            prob_dict = {}
            for deck in deck_permutations:
                prob_dict[tuple(deck)] = self.p_of_hand_given_distribution(deck)
            prob_dict_ordered_by_prob = dict(OrderedDict(sorted(prob_dict.items(), key=lambda item: item[1], reverse=True)))

            possible_distributions = []

            for key, value in prob_dict_ordered_by_prob.items():
                if value == list(prob_dict_ordered_by_prob.values())[0]:
                    possible_distributions.append(list(key))
                else:
                    break

            # probs = sorted(list(prob_dict.values()), reverse = True)

            goal_suit = []
            for lst in possible_distributions:
                goal = self.identify_goal_suit(lst)
                goal_suit.append(goal) if goal not in goal_suit else None

            # if len(goal_suit) >= 2:
            #     goal_suit = goal_suit[0:2]

            return goal_suit
        
        elif self.amt_players == 5:
            pass

    def long_suit_no_info(self):
        pass

    def goal_suit_with_moves(self):
        pass

    def long_suit_with_moves(self):
        pass

    def __str__(self):
        string = "Given hand: "
        for card in self.converted_hand:
            string += f"{card}, "
        return string[:-2]

if __name__ == "__main__":
    dist_list = [('a', 12), ('d', 10), ('h', 8), ('s', 10)]
    ai = AI(4, randomly_give_cards(4, [('a', 12), ('d', 10), ('h', 8), ('s', 10)]))

    goal_suit = ai.identify_goal_suit(dist_list)
    goal_color = ai.identify_goal_color_given_dist(dist_list)

    print(f"The goal suit is {goal_suit} and the goal color is {goal_color}")
        #   "\n",
        #   ai.goal_suit_no_info())

    correct_color = 0
    correct_suit = 0
    trials = 10000

    true_color = ai.identify_goal_color_given_dist([('a', 12), ('d', 10), ('h', 8), ('s', 10)])
    true_suit = ai.identify_goal_suit([('a', 12), ('d', 10), ('h', 8), ('s', 10)])
    for i in range(trials):
        ai = AI(4, randomly_give_cards(4, [('a', 12), ('d', 10), ('h', 8), ('s', 10)]))
        
        suit_guess = ai.goal_suit_no_info()
        color_guess = ai.color_guess(suit_guess)
        # print(color_guess)
        if true_color == color_guess:
            correct_color += 1
        if true_suit == suit_guess[random.randint(0, len(suit_guess)-1)]:
            correct_suit += 1

    ai_correct_color_rate = correct_color/trials
    ai_correct_suit_rate = correct_suit/trials
    print(f"AI correct color rate: {ai_correct_color_rate} \nAI correct suit rate: {ai_correct_suit_rate}")

# test continuation...