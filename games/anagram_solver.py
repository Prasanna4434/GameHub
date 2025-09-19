import itertools

class AnagramSolver:
    def __init__(self):
        self.word_list = ['cat','dog','listen','silent','evil','vile','fired','fried']

    def play(self):
        word = input("Enter a word to find anagrams: ").lower()
        perms = set([''.join(p) for p in itertools.permutations(word)])
        valid_anagrams = [w for w in perms if w in self.word_list and w != word]
        if valid_anagrams:
            print("Valid anagrams found:", ', '.join(valid_anagrams))
        else:
            print("No valid anagrams found")
