from functions import encipher, decipher, loc_keywds

def test_encipher():
    assert callable(encipher)

    # test for short string, small shift number
    assert isinstance(encipher('abcde', 5), str)
    assert encipher('abcde', 5) == 'fghij'
    assert encipher('ABCDE', 5) == 'fghij'

    # test for longer strings, larger shift numbers
    assert isinstance(encipher("The quick brown fox jumps over the lazy dog", 53), str)
    assert encipher("The quick brown fox jumps over the lazy dog", 53) == 'uif rvjdl cspxo gpy kvnqt pwfs uif mbaz eph'
    assert encipher("THE quick brown fox Jumps over the lazy dog", 89) == 'esp bftnv mczhy qzi ufxad zgpc esp wlkj ozr'

    # test for longer strings including punctuation,  and numbers
    assert  encipher("The quick!!! brown 4ox jump$ 0ver the l@zy d*g.", 24) == 'rfc osgai!!! zpmul 4mv hskn$ 0tcp rfc j@xw b*e.'


def test_decipher():
    assert callable(decipher)

    assert isinstance(decipher('txlun', 3), str)
    assert decipher('txlun', 3) == 'quirk'
    assert decipher('TXLUN', 3) == 'quirk'

    assert isinstance(decipher('apm pil i pijqb wn bisqvo apwemza qv tmuwvilm.', 8), str)
    assert decipher('apm pil i pijqb wn bisqvo apwemza qv tmuwvilm.', 8) == 'she had a habit of taking showers in lemonade.'
    assert decipher('apm pil i pijqb wn bisqvo apwemza qv tmuwvilm.', 14) == 'mby bux u buvcn iz nuecha mbiqylm ch fygihuxy.'

    assert decipher("$pm pil i pijqb... wn bisqvo apwemza qv??? tmuwvilm.", 8) == '$he had a habit... of taking showers in??? lemonade.'


def test_loc_keywds():
    assert callable(loc_keywds)
    assert isinstance((loc_keywds('whvw whvw whvw whvw rrsv', 'test', 3)), int)

    assert loc_keywds("xy... co dqcu yi zqdysq!!!! co vqlehyju sebeh yi fkhfbu, qdt co cec'i dqcu yi cqhyq", 'my', 250) == 3
    assert loc_keywds('whvw whvw whvw whvw rrsv', 'test', 3) == 4

    # testing that having parameter report=True returns a message
    assert loc_keywds("xy... dqcu zqdysq!!!! vqlehyju sebeh fkhfbu, qdt co cec'i dqcu yi cqhyq", 'my', 250, True) == 'Your keyword appears in the enciphered message 1 time.'
    assert loc_keywds("xy... co dqcu zqdysq!!!! co vqlehyju sebeh fkhfbu, qdt co cec'i dqcu yi cqhyq", 'my', 250, True) == 'Your keyword appears in the enciphered message 3 times.'
    assert loc_keywds("xy... dqcu zqdysq!!!! vqlehyju sebeh fkhfbu, qdt cec'i dqcu yi cqhyq", 'my', 250, True) == 'Your keyword appears in the enciphered message 0 times.'
    

    

