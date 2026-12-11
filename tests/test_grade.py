
def is_test(score:int, minimun:int)->bool:
    if score >= minimun:
        return True
    else:
        return False
    
def test_equal_score_passes():
    assert is_test(75, 75) == True
    
def test_lower_score_fails():
    assert is_test(74, 75) == False

    