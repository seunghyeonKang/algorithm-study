def solution(s):
    if len(s) not in (4, 6):
        return False
    for x in s:
        if not ("0" <= x <= "9"):
            return False
    return True