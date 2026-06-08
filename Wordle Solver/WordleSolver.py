import random
import string


# Function to generate a random 4-letter word with unique letters
def generate_word():
    letters = random.sample(string.ascii_uppercase, 4)
    return ''.join(letters)


# Initialize the slots and the alphabet lists
def initialize_slots():
    alphabet = list(string.ascii_uppercase)
    return [alphabet.copy() for _ in range(4)]


# Update slots based on user input
def update_slots(word, symbols, slots, negatives, plus_list):
    for i, symbol in enumerate(symbols):
        letter = word[i]
        if symbol == '-':
            for slot in slots:
                if letter in slot:
                    slot.remove(letter)
            if letter not in negatives:
                negatives.append(letter)
        elif symbol == '=':
            slots[i] = [letter]
            for j in range(4):
                if j != i and letter in slots[j]:
                    slots[j].remove(letter)
        elif symbol == '+':
            if letter in slots[i]:
                slots[i].remove(letter)
            if letter not in plus_list:
                plus_list.append(letter)
    enforce_plus_rule(slots, plus_list)


# Enforce the plus rule
def enforce_plus_rule(slots, plus_list):
    # Essential letters (If there are four + and = then all of them are essential letters)
    single_letter_slots = [slot[0] for slot in slots if len(slot) == 1]
    essential_letters = set(plus_list + single_letter_slots)

    if len(essential_letters) == 4:
        for i in range(4):
            slots[i] = [letter for letter in slots[i] if letter in essential_letters]

    # If a plus exists in only one slot, it's the answer to that slut!
    for letter in plus_list:
        occurrences = [i for i in range(4) if letter in slots[i]]
        if len(occurrences) == 1:
            slot_index = occurrences[0]
            slots[slot_index] = [letter]


# Calculate the total length of all slot lists
def calculate_total_length(slots):
    return sum(len(slot) for slot in slots)


# Choose the next guess
def next_guess(slots):
    possible_words = generate_possible_words(slots)
    # possible_words = backtrack(slots)
    next_word = random.choice(possible_words)

    return next_word


# Generate possible words from current slots
def generate_possible_words(slots):
    from itertools import product

    all_combinations = product(*slots)
    possible_words = [''.join(comb) for comb in all_combinations if len(set(comb)) == 4]

    # print(possible_words)
    return possible_words


# Generate possible words using classic backtracking

def backtrack(slots):
    def backtrack_helper(index, path, used_letters):
        if index == len(slots):
            possible_words.append(''.join(path))
            return True
        for letter in slots[index]:
            if letter not in used_letters:
                path.append(letter)
                used_letters.add(letter)
                if backtrack_helper(index + 1, path, used_letters):
                    return True
                path.pop()
                used_letters.remove(letter)
        return False

    possible_words = []
    backtrack_helper(0, [], set())
    return possible_words


# Main
def main():
    word = generate_word()
    slots = initialize_slots()
    negatives = []
    plus_list = []

    print(f"\nInitial word: {word}")

    while calculate_total_length(slots) > 4:
        print("\nCurrent slots and their lengths:")
        for i, slot in enumerate(slots):
            print(f"Slot {i + 1}: {slot} (Length: {len(slot)})")

        symbols = input("Enter symbols (e.g., +=-=): ").strip().upper()
        update_slots(word, symbols, slots, negatives, plus_list)

        word = next_guess(slots)
        print(f"\nNext guess: {word}")

    print("\nFinal slots:")
    for i, slot in enumerate(slots):
        print(f"Slot {i + 1}: {slot} (Length: {len(slot)})")

    print(f"\nGame completed.\nThe answer is {word}!")


if __name__ == "__main__":
    main()
