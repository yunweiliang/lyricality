import re 
import numpy as np 

VOLUE_GROUPS = re.compile(r"[aeiouy]+")


def tokenize(text):
    return re.findall(r"[a-z]+", text.lower())

def count_syllables(word):
    n = len(VOLUE_GROUPS.findall(word))
    if word.endswith("e") and n > 1:
        n -= 1 
    return max(n, 1)


def alliteration_rate(lines):
    hits = total = 0 
    for line in lines:
        words = tokenize(line) 
        for a, b in zip(words, words[1:]):
            total += 1 
            hits += a[0] == b[0]
    return hits / total  if total else 0.0

def end_suffix_match(lines):
    ends = [tokenize(l)[-1] for l in lines if tokenize(l)]
    pairs = [(ends[i], ends[i + 2]) for i in range(len(ends) - 2)]
    return float(np.mean(a[-2:] == b[2:] for a, b in pairs)) if pairs else 0.0


def sonnet_features(lines):
    words = [w for l in lines for w in tokenize(l)]
    syl = [count_syllables(w) for w in words]
    letters = "".join(words)

    return {
        "n_lines": len(lines),
        "mean_words_per_line": len(words) / len(lines),
        "type_token_ratio": len(set(words)) / len(words),
        "mean_syllables_per_word": float(np.mean(syl)),
        "alliteration_rate": alliteration_rate(lines),
        "end_suffix_match": end_suffix_match(lines),
        "vowel_ratio": sum(c in "aeiouy" for c in letters) / len(letters),
        "comma_rate": sum(l.count(",") for l in lines) / len(lines)
    }