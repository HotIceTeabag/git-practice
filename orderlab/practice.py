def heal(max_hp:int, cur_hp:int, amount:int)->int:
    if(cur_hp < 1):raise ValueError("Invalid Cur_HP")
    elif(amount < 1): raise ValueError("Invalid Heal")
    cur_hp += amount
    if(max_hp < cur_hp):cur_hp = max_hp
    
    return cur_hp

def heal_from_csv