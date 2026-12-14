"""
Poker module for Exercise Q9 (Lecture 1).

The Card and Deck classes are taken from the lecture notebook L01_python.ipynb.
"""

import random


class Card:

    def __init__(self, suit=1, rank=2):
        if suit < 1 or suit > 4:
            print("invalid suit, setting to 1")
            suit = 1

        self.suit = suit
        self.rank = rank

    def value(self):
        """ we want things order primarily by rank then suit """
        return self.suit + (self.rank-1)*14

    def __lt__(self, other):
        return self.value() < other.value()

    def __eq__(self, other):
        return self.rank == other.rank and self.suit == other.suit

    def __repr__(self):
        return self.__str__()

    def __str__(self):
        suits = [u"♠",  # spade
                 u"♥",  # heart
                 u"♦",  # diamond
                 u"♣"]  # club

        r = str(self.rank)
        if self.rank == 11:
            r = "J"
        elif self.rank == 12:
            r = "Q"
        elif self.rank == 13:
            r = "K"
        elif self.rank == 14:
            r = "A"

        return r + ':' + suits[self.suit-1]


class Deck:
    """ the deck is a collection of cards """

    def __init__(self):

        self.nsuits = 4
        self.nranks = 13
        self.minrank = 2
        self.maxrank = self.minrank + self.nranks - 1

        self.cards = []

        for rank in range(self.minrank, self.maxrank+1):
            for suit in range(1, self.nsuits+1):
                self.cards.append(Card(rank=rank, suit=suit))

    def shuffle(self):
        random.shuffle(self.cards)

    def get_cards(self, num=1):
        hand = []
        for n in range(num):
            hand.append(self.cards.pop())

        return hand

    def __str__(self):
        string = ""
        for c in self.cards:
            string += str(c) + " "
        return string


def is_three_of_a_kind(hand):
    """Return True if the 5-card hand is a three of a kind (and not a full house)."""
    counts = {}
    for card in hand:
        if card.rank in counts:
            counts[card.rank] += 1
        else:
            counts[card.rank] = 1

    # three of a kind: one rank appears 3 times, the other two ranks once each
    return sorted(counts.values()) == [1, 1, 3]


def play_hands(n_hands):
    """Play n_hands hands of 5 cards and return how many are three of a kind."""
    n_three = 0

    for i in range(n_hands):
        deck = Deck()
        deck.shuffle()
        hand = deck.get_cards(5)
        if is_three_of_a_kind(hand):
            n_three += 1

    return n_three
