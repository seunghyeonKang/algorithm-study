def solution(s):
    answer = 0
    
    for x in s:
        if x == "p":
            answer += 1
        elif x == "P":
            answer += 1
        elif x == "y":
            answer -= 1
        elif x == "Y":
            answer -= 1
            
    return answer == 0