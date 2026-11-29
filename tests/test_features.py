from src.features import count_syllables, alliteration_rate 


def test_syllables(): 
    assert count_syllables("love") == 1
    assert count_syllables("enemy") == 3
    assert count_syllables("summer") == 2

def test_alliteration():
    assert alliteration_rate(["big bad bear"]) == 1.0
    assert alliteration_rate(["how many"]) == 0