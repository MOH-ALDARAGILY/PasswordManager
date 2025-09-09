import random


class Password:
    SMALL_LETTERS = [
        "a",
        "b",
        "c",
        "d",
        "e",
        "f",
        "g",
        "h",
        "i",
        "j",
        "k",
        "l",
        "m",
        "n",
        "o",
        "p",
        "q",
        "r",
        "s",
        "t",
        "u",
        "v",
        "w",
        "x",
        "y",
        "z",
    ]
    CAP_LETTERS = [
        "A",
        "B",
        "C",
        "D",
        "E",
        "F",
        "G",
        "H",
        "I",
        "J",
        "K",
        "L",
        "M",
        "N",
        "O",
        "P",
        "Q",
        "R",
        "S",
        "T",
        "U",
        "V",
        "W",
        "X",
        "Y",
        "Z",
    ]
    NUMBERS = ["0", "1", "2", "3", "4", "5", "6", "7", "8", "9"]
    SYMBOLS = ["!", "#", "$", "%", "&", "(", ")", "*", "+"]

    def __init__(
        self,
        num_of_cap_letters=random.randint(2, 4),
        num_of_small_letters=random.randint(2, 4),
        num_of_symbols=random.randint(2, 4),
        num_of_numbers=random.randint(8, 10),
    ):
        self.num_of_cap_letters = num_of_cap_letters
        self.num_of_small_letters = num_of_small_letters
        self.num_of_symbols = num_of_symbols
        self.num_of_numbers = num_of_numbers

        self.password = []
        self.generate_password()

    def generate_password(self):
        self.password.extend(
            [
                random.choice(Password.CAP_LETTERS)
                for _ in range(self.num_of_cap_letters)
            ]
        )
        self.password.extend(
            [
                random.choice(Password.SMALL_LETTERS)
                for _ in range(self.num_of_small_letters)
            ]
        )
        self.password.extend(
            [random.choice(Password.SYMBOLS) for _ in range(self.num_of_symbols)]
        )
        self.password.extend(
            [random.choice(Password.NUMBERS) for _ in range(self.num_of_numbers)]
        )
        random.shuffle(self.password)

    def get_password(self):
        return "".join(self.password)
