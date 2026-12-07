def solution(s):
    list = [int(x) for x in s.split(" ")]
    return str(min(list)) + " " + str(max(list))
