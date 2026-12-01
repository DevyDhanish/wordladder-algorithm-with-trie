import argparse
import colorama
import json

LOW = []

def log(tag, msg):
    print(f"{tag} : {msg}")

def logi(msg):
    print(f"{colorama.Fore.GREEN}")
    log("Info", msg)
    print(f"{colorama.Fore.RESET}")

def loge(msg):
    print(f"{colorama.Fore.RED}")
    log("Error", msg)
    print(f"{colorama.Fore.RESET}")

def grace_exit(code):
    logi(f"Exiting with code {code}")
    exit(code)

class Options():
    def __init__(self, startword, targetword):
        self.start_word = startword
        self.target_word = targetword

        if len(self.start_word) != len(self.target_word):
            loge("Start word and target word has to be of same length")
            grace_exit(0)



import string
from collections import deque


def check_if_valid(word, trie):
    node = trie
    for ch in word:
        node = node.get(ch)
        if node is None:
            return False
    return node.get("_end", False)


def neighbors(word, trie):
    """All valid words that differ from `word` by exactly one letter."""
    for i in range(len(word)):
        for ch in string.ascii_lowercase:
            if ch == word[i]:
                continue
            candidate = word[:i] + ch + word[i + 1:]
            if check_if_valid(candidate, trie):
                yield candidate


def find_ladder(start, target, trie):
    """BFS: returns the shortest list of words from start to target, or None."""
    if start == target:
        return [start]

    parent = {start: None}
    queue = deque([start])

    while queue:
        current = queue.popleft()
        for nxt in neighbors(current, trie):
            if nxt in parent:
                continue
            parent[nxt] = current
            if nxt == target:
                # rebuild path
                path = [nxt]
                while parent[path[-1]] is not None:
                    path.append(parent[path[-1]])
                return path[::-1]
            queue.append(nxt)

    return None


def main(ops, data):
    start, target = ops.start_word.lower(), ops.target_word.lower()

    if not check_if_valid(start, data) or not check_if_valid(target, data):
        print("Start or target word is not in the dictionary.")
        grace_exit(1)

    res = find_ladder(start, target, data)

    if res is None:
        print("No ladder found.")
        grace_exit(1)

    print(res)
    grace_exit(0)


if __name__ == "__main__":
    

    parser = argparse.ArgumentParser(
        description="Word Ladder Game: Transform a starting word into a target word."
    )

    parser.add_argument("-s", "--startword", type=str, help="The starting word")
    parser.add_argument("-t", "--targetword", type=str, help="The target word")

    args = parser.parse_args()

    options = Options(args.startword, args.targetword)

    with open("trie_words.json" , "r") as data_file:

        data = json.load(data_file)

        main(options, data[str(len(options.start_word))])