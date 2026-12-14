# Python Slot Machine

import random

def spin_row():
    symbols = ['🍒', '🍉', '🍋', '🔔', '⭐']

    return [random.choice(symbols) for _ in range(3)]

def print_row(row):
    print("****************")
    print("  |  ".join(row))
    print("****************")

def get_payout(row, bet):
    if row[0] == row[1] == row[2]:
        if row[0] == '🍒':
            return bet * 3
        if row[0] == '🍉':
            return bet * 4
        if row[0] == '🍋':
            return bet * 5
        if row[0] == '🔔':
            return bet * 10
        if row[0] == '⭐':
            return bet * 20
    return 0

def main():
    print("*************************")
    print("Welcome to Python Slots  ")
    print("Symbols: 🍒 🍉 🍋 🔔 ⭐")
    print("*************************")

    balance = int(input("Enter the deposit money: "))

    while balance > 0:
        print(f"Current Balance: Rs {balance:.2f}")

        bet = input("Place your bet amount: ")

        if not bet.isdigit():
            print("Enter a valid number.")
            continue

        bet = int(bet)

        if bet > balance:
            print("Insufficient Balance.")
            continue

        if bet <= 0:
            print("Bet must be greater than 0.")
            continue

        balance -= bet

        row = spin_row()
        print("Spinning....\n")
        print_row(row)

        payout = get_payout(row, bet)

        if payout > 0:
            print(f"You won: Rs {payout}.")
        else:
            print("Sorry you lost this round.")

        balance += payout

        play_again = input("Do you want to play again? (Y/N): ").upper()

        if play_again != "Y":
            break
    
    print("*********************************************")
    print(f"Game Over! Your final balance is Rs {balance}.")
    print("*********************************************")


if __name__ == "__main__":
    main()