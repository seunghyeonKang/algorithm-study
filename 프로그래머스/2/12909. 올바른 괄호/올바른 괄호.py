def solution(s):
    answer = True
    temp = 0
    
    for x in s:
        if x == "(":
            temp += 1
        else:
            temp -= 1
        if temp < 0:
            answer = False
            break
            
    if temp != 0:
        answer = False
        
    return answer

# 열리면 +1, 닫히면 -!
# 마지막에 0으로 끝나야 함
# 중간에 절대 음수가 되면 안 됨