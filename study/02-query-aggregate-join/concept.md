# 02. 조건 조회·집계·결합 · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [이전 챕터](../01-python-pandas/concept.md) · [다음 챕터](../03-eda-visualization/concept.md)

## SQL 경험을 Pandas에 연결하기

조건을 조합할 때 각 비교식을 괄호로 감싸고 `&` 또는 `|`를 사용합니다. `loc`는 라벨이나 조건으로 선택하고 `iloc`는 위치로 선택합니다. 슬라이싱에서 `iloc[:3]`은 위치 0~2를 고릅니다.

| 작업 | Pandas | 주의점 |
| --- | --- | --- |
| WHERE | `df.loc[조건, 열]` | `and` 대신 `&` |
| ORDER BY | `sort_values(...)` | 내림차순은 `ascending=False` |
| COUNT(*) | `groupby(...).size()` | 결측치가 들어 있는 행도 셈 |
| COUNT(컬럼) | `groupby(...)[열].count()` | 선택한 열의 결측 제외 |
| JOIN / UNION ALL | `merge` / `concat` | 조인 키 중복과 열 이름 확인 |

## 실행 예제

```python
import pandas as pd

df = pd.read_csv("study/data/customers.csv")
plans = pd.read_csv("study/data/plans.csv")
selected = df.loc[(df["tenure"] >= 12) & (df["region"] == "East"),
                  ["customer_id", "monthly_fee"]]
print(selected.sort_values("monthly_fee", ascending=False).head())

summary = df.groupby("plan", as_index=False).agg(
    rows=("customer_id", "size"), average_fee=("monthly_fee", "mean")
)
joined = summary.merge(plans, on="plan", how="left", validate="one_to_one")
print(joined)
```

고객 원본처럼 한 요금제에 여러 행이 있으면 고유한 요금제 표와의 관계는 `many_to_one`입니다. 결합 전후 행 수를 비교하면 예상치 못한 행 증가를 잡기 쉽습니다.

[판다스 그룹 집계 가이드](https://pandas.pydata.org/docs/user_guide/groupby.html)
