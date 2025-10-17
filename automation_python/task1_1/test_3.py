from soap import checkTest

def test_step1(good_word, bad_word):
    assert good_word in checkTest(bad_word)