from src.features import count_syllables, alliteration_rate, end_suffix_match
from src.load import load_sonnets


def test_syllables():
    assert count_syllables("love") == 1
    assert count_syllables("enemy") == 3
    assert count_syllables("summer") == 2


def test_alliteration():
    assert alliteration_rate(["big bad bear"]) == 1.0
    assert alliteration_rate(["how many"]) == 0


def test_end_suffix_match():
    # lines 1 and 3 end in "ove" / "ove"; lines 2 and 4 in "ay" / "ay"
    assert end_suffix_match(["a love", "a day", "a dove", "a way"]) == 1.0
    assert end_suffix_match(["a love", "a day", "a tree", "a way"]) == 0.5


def test_load_sonnets(tmp_path):
    f = tmp_path / "s.txt"
    f.write_text("*** START OF X ***\nhdr\n\nI\n\nline one\nline two\n\nII\n\nline three\n*** END OF X ***\n")
    assert load_sonnets(f) == [["line one", "line two"], ["line three"]]
