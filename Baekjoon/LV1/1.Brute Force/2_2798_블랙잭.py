#1.list안에 map을 넣을 수 있음
#2.조합은 for 문 3개로 만들수 있음. 조합이 많아질수록 for문이 불리할 가능성 존재
#3.초기화(중요)- 도전자, 챔피언- 챔피언(초기화 변수로 지정), 도전자(중간에 생성됨)
#4.가장 큰", "최소의", "최적의", "최대한" 같은 단어가 나오면, 100% 비교가 필요하다는 신호

N, M = map(int, input().split())
cards = list(map(int, input().split()))
max_sum = 0
for i in range(N):
    for j in range(i+1, N):
        for k in range(j+1, N):
        
            current_sum = cards[i] + cards[j] + cards[k]
            if current_sum <= M:
                if current_sum > max_sum:
                    max_sum = current_sum
                    
                    
print(max_sum)


