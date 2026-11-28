# [level 1] 수박수박수박수박수박수? - 12922 

[문제 링크](https://school.programmers.co.kr/learn/courses/30/lessons/12922) 

### 성능 요약

메모리: 11.3 MB, 시간: 0.45 ms

### 구분

코딩테스트 연습 > 연습문제

### 채점결과

정확성: 100.0<br/>합계: 100.0 / 100.0

### 제출 일자

2026년 11월 28일 23:38:37

### 문제 설명

<p>길이가 n이고, "수박수박수박수...."와 같은 패턴을 유지하는 문자열을 리턴하는 함수, solution을 완성하세요. 예를들어 n이 4이면 "수박수박"을 리턴하고 3이라면 "수박수"를 리턴하면 됩니다.</p>

<h5>제한 조건</h5>

<ul>
<li>n은 길이 10,000이하인 자연수입니다.</li>
</ul>

<h5>입출력 예</h5>
<table class="table">
        <thead><tr>
<th>n</th>
<th>return</th>
</tr>
</thead>
        <tbody><tr>
<td>3</td>
<td>"수박수"</td>
</tr>
<tr>
<td>4</td>
<td>"수박수박"</td>
</tr>
</tbody>
      </table>

> 출처: 프로그래머스 코딩 테스트 연습, https://school.programmers.co.kr/learn/challenges

# 📌 Code Review 📌

## 01. 기존 풀이
```python
def solution(n):
    answer = ""
    for i in range(0, n):
        if (i % 2 == 0):
            answer += "수"
        else:
            answer += "박"
    return answer
```

## 02. AI 피드백 & 사전지식
- 불필요한 시작값 `0`을 생략해 `range(0, n)` 대신 `range(n)`으로 작성한다.
- 반복문과 `if/else` 분기 대신 `"수박"`을 `((n + 1) // 2)`번 곱한 뒤 `[:n]`으로 슬라이싱해 길이 `n`만큼 자른다.

## 03. 개선 풀이: 더 파이썬다운 풀이
```python
def solution(n):
    return ("수박" * ((n + 1) // 2))[:n]
```
