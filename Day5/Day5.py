vowels = 0
double_letters = False
nice = 0

with open("Day5/input.txt") as f:
    for word in f:
        word = word.strip()
        vowels = 0
        double_letters = False

        for char in word:
            if char in "aeiou":
                vowels += 1

        for i in range(len(word) - 1):
            if word[i] == word[i+1]:
                double_letters = True
        if vowels >= 3 and double_letters:
            if "ab" not in word and "cd" not in word and "pq" not in word and "xy" not in word:
                nice += 1

print(nice)