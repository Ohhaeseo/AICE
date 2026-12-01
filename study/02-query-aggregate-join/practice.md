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

## 문제 풀이와 코드 리뷰

위 문제를 풀고, 아래에서 지정 변수와 결과를 한 줄씩 비교해보세요.

### 1번 · 조건에 맞는 행을 고르고 정렬하기

#### 전체 풀이

```python
is_west = df["region"] == "West"
is_long_term = df["tenure"] >= 12
selected = df.loc[is_west & is_long_term, ["customer_id", "tenure"]]
west_members = selected.sort_values("tenure", ascending=False)

west_members
```

#### 코드 한 줄씩 읽기

1. `is_west = ...`는 고객 한 명씩 `region` 값이 정확히 `"West"`인지 비교해요. `==`는 두 값이 같은지 묻고, `=`는 계산 결과를 변수에 담아요.
2. `is_long_term = ...`는 `tenure`가 12 이상인지 비교해요. 정확히 12개월인 고객도 포함해요.
3. `selected = df.loc[...]`에서 쉼표 **앞**은 남길 행, **뒤**는 가져올 열이에요. 열 목록에 `customer_id`와 `tenure`를 넣어요.
4. `selected.sort_values(...)`는 골라낸 표를 가입 기간이 긴 순서로 정렬해요. 반환된 표를 `west_members`에 저장합니다.
5. 마지막 줄 `west_members`는 JupyterLab에서 결과를 보여줘요. 결과에 두 열만 있고, 가입 기간이 12보다 작은 값은 없어야 합니다.

### 2번 · 요금제별 행 수와 평균을 한 표에 담기

#### 전체 풀이

```python
grouped = df.groupby("plan", as_index=False)
plan_stats = grouped.agg(
    rows=("monthly_fee", "size"),
    known_fees=("monthly_fee", "count"),
    avg_fee=("monthly_fee", "mean"),
)

plan_stats
```

#### 코드 한 줄씩 읽기

1. `grouped = df.groupby(...)`는 `plan`이 같은 고객끼리 묶어 계산할 준비를 해요. `as_index=False`를 설정하면 묶음 이름인 `plan`이 결과 표의 일반 열로 남아요.
2. `plan_stats = grouped.agg(...)`는 괄호 안의 계산을 요금제마다 실행하고, 한 표로 만들어 `plan_stats`에 담아요.
3. `rows=("monthly_fee", "size")`는 빈칸까지 포함해 그룹의 전체 행 수를 세고 그 숫자를 `rows` 열에 담아요.
4. `known_fees=("monthly_fee", "count")`는 `monthly_fee`에 값이 있는 행을 세서 `known_fees`에 담아요.
5. `avg_fee=("monthly_fee", "mean")`는 기록된 월 요금의 평균을 계산해 `avg_fee`에 담아요.

결과는 요금제별 한 행씩 총 3행입니다. `rows` 합계는 **244**, `known_fees` 합계는 **231**이에요.

### 3번 · 고객 표에 지원 등급 붙이기

고객마다 가입한 요금제를 보고, 요금제 표에서 그에 맞는 지원 등급을 찾아 붙여요. 예를 들어 `C0002`의 요금제가 `Basic`이면 `plans`에서 `Basic`을 찾아 `Standard`를 붙입니다.

#### 전체 코드

```python
support_lookup = plans[["plan", "support_level"]]

enriched = df.merge(
    support_lookup,
    on="plan",
    how="left",
    validate="many_to_one",
)

enriched[["customer_id", "plan", "support_level"]].head(5)
```

#### 코드 한 줄씩 읽기

| 코드 | 하는 일 |
| --- | --- |
| `support_lookup = plans[["plan", "support_level"]]` | 비교할 요금제 이름과 가져올 지원 등급을 골라 두 열짜리 표에 담아요. |
| `enriched = df.merge(support_lookup, ...)` | `df`를 왼쪽 고객 표로, `support_lookup`을 오른쪽 요금제 표로 두고 연결해요. 완성된 표를 `enriched`에 저장합니다. |
| `on="plan"` | 두 표의 `plan` 값이 같은 행끼리 짝지어요. 고객 ID는 각 고객을 구분하는 열이고, 이번에 두 표를 연결하는 기준은 요금제예요. |
| `how="left"` | 왼쪽 고객 표의 행을 모두 남겨요. 오른쪽에서 요금제를 못 찾으면 고객 행은 남고 지원 등급이 `NaN`으로 표시돼요. |
| `validate="many_to_one"` | 여러 고객이 한 요금제에 연결될 때, 오른쪽 요금제 표에 같은 요금제가 두 줄 이상 있는지 검사해요. 중복이 있으면 오류를 알려줍니다. |
| `enriched[[...]].head(5)` | 결과에서 확인용으로 세 열과 처음 다섯 행만 보여줘요. `enriched` 변수에는 전체 표가 들어 있어요. |

#### 결과 확인

```python
print("결합 전 행 수", len(df))
print("결합 후 행 수", len(enriched))
print("지원 등급이 빈 행 수", enriched["support_level"].isna().sum())
```

연습 데이터에서는 순서대로 **244**, **244**, **0**이 나와요. `len(...)`은 행 수를 세고, `isna().sum()`은 빈칸을 찾아 그 개수를 세요. 전체 결과는 기존 10열에 `support_level`이 추가된 **244행 × 11열**입니다.

### 4번 · 앞뒤 행을 위아래로 이어 붙이기

#### 전체 풀이

```python
first_ten = df.head(10)
last_ten = df.tail(10)
sample_rows = pd.concat([first_ten, last_ten], axis=0, ignore_index=True)

sample_rows
```

#### 코드 한 줄씩 읽기

1. `first_ten = df.head(10)`은 처음 10행을 `first_ten`에 저장해요.
2. `last_ten = df.tail(10)`은 마지막 10행을 `last_ten`에 저장해요. 마지막 행을 맨 앞으로 뒤집는 동작은 없어요.
3. `[first_ten, last_ten]`은 붙일 표 두 개를 순서대로 담은 리스트예요.
4. `axis=0`은 행을 늘리는 방향으로 붙이라는 뜻이에요. `ignore_index=True`로 결과의 행 번호를 새로 매기고, 완성된 표는 `sample_rows`에 저장해요.
5. `sample_rows`에는 **20행 × 10열**이 있고 인덱스는 **0~19**입니다.

`merge`가 **같은 요금제를 찾아 옆에 새 열을 붙이는 작업**이라면, 이번 `concat`은 **두 표를 순서대로 위아래에 쌓는 작업**이에요.
