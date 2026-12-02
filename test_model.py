from data_loader import load_data
from sleep_model import profile, factor_values, score, improve

def test_example():
    d=load_data(); u=profile(20,'men','student','yes','yes','yes',3)
    assert u['pet']=='1-3 years'
    assert abs(score(factor_values(d,u))-(100-(24.12+25.85+24.31+29.30+28.11+24.73)/6))<1e-9
    v,_=improve(d,u)
    assert abs(score(factor_values(d,v))-score(factor_values(d,u))-4.5/6)<1e-9

def test_boundaries():
    assert profile(25,'men','student','no','no','no',0)['age']=='18-25'
    assert profile(26,'men','student','no','no','yes',3.1)['pet']=='>3 years'
    try: profile(17,'men','student','no','no','no',0)
    except ValueError: pass
    else: raise AssertionError('Invalid age accepted')
if __name__=='__main__':
    test_example(); test_boundaries(); print('All checks passed')

