from enum import Enum
import random


class Suit(Enum):
    SPADES, HEARTS, CLUBS, DIAMONDS = range(4)


class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __repr__(self):
        suites = "♠♥♣♦"
        ranks = ["", "A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
        return f"{suites[self.suit.value]}{ranks[self.rank]}"

    def __lt__(self, other):
        if self.suit.value == other.suit.value:
            return self.rank < other.rank
        return self.suit.value < other.suit.value


class Pocker:
    def __init__(self):
        self.cards = [Card(suit, rank) for suit in Suit for rank in range(1, 14)]
        self.current = 0

    def shuffle(self):
        self.current = 0
        random.shuffle(self.cards)

    def delivery(self):
        card = self.cards[self.current]
        self.current += 1
        return card


class Player:
    def __init__(self, name):
        self.name = name
        self.hand = []

    def get_card(self, card):
        self.hand.append(card)

    def show_hand(self):
        # self.sort_hand()
        print(f"{self.name}的牌是{len(self.hand)}张：{self.hand}")

    def sort_hand(self):
        self.hand.sort()

    def sum_hand(self):
        sum = 0
        for card in self.hand:
            # 索引
            sum += 0.5 if card.rank > 10 else card.rank
        return sum


pocker = Pocker()
pocker.shuffle()
players = [Player(name) for name in ["张三", "李四", "王五"]]
while pocker.current < len(pocker.cards):
    for player in players:
        if player.sum_hand() < 10.5:
            (
                player.get_card(pocker.delivery())
                if pocker.current < len(pocker.cards)
                else None
            )

    if any(player.sum_hand() == 10.5 for player in players):
        print("有玩家赢了")
        break

    if all(player.sum_hand() > 10.5 for player in players):
        print("平局")
        break

for player in players:
    player.show_hand()

print(type(object))
