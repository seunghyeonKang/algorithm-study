def solution(arr1, arr2):
    answer = arr1
    for i in range(0, len(arr1)):
        for j in range(0, len(arr1[0])):
            answer[i][j] += arr2[i][j]
    return answer