# 02. 조건 조회·집계·결합 · 실습

[전체 목차](../README.md) · [개념 보기](concept.md) · [이전 챕터](../01-python-pandas/practice.md) · [다음 챕터](../03-eda-visualization/practice.md)

## 시작 코드

```python
import pandas as pd

df = pd.read_csv("study/data/customers.csv")
plans = pd.read_csv("study/data/plans.csv")
```

## 문제

1. West 지역이며 가입 기간이 12개월 이상인 행에서 `customer_id`와 `tenure`를 선택하세요. 가입 기간을 내림차순으로 정렬해 `west_members`에 저장하세요.
2. 요금제별 전체 행 수 `rows`, 요금이 기록된 행 수 `known_fees`, 평균 월 요금 `avg_fee`를 한 표 `plan_stats`에 저장하세요.
3. 고객 표에 `plans`의 `support_level`을 붙여 `enriched`에 저장하세요. 고객 행은 전부 유지하세요.
4. 원본의 앞 10행과 마지막 10행을 행 방향으로 붙여 `sample_rows`를 만들고, 인덱스를 0부터 다시 매기세요.

## 확인 기준

- `plan_stats`의 `rows`를 합하면 244이고 `known_fees`를 합하면 그보다 작습니다.
- `enriched`는 244행이고 `support_level`에 결측치가 없습니다.
- `sample_rows` 뒤쪽 인덱스는 19입니다.
