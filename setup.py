import json

def insert_word(trie, word):
    current = trie

    for letter in word:
        current = current.setdefault(letter, {})

    current["_end"] = True


def set_data(file_path, output_file):
    to_write = {}

    with open(file_path, "r") as word_file:
        data = json.load(word_file)

        for word in data:
            word = word.lower()

            if not word.isalpha():
                continue

            length = len(word)

            # Create a Trie for this word length if it doesn't exist
            to_write.setdefault(length, {})

            # Insert the word into the corresponding Trie
            insert_word(to_write[length], word)

    with open(output_file, "w") as out_file:
        json.dump(to_write, out_file)

    print("Trie successfully generated!")


set_data("words_dictionary.json", "trie_words.json")