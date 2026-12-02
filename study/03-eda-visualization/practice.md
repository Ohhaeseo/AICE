# 03. 탐색·통계·시각화 · 실습

[전체 목차](../README.md) · [개념 보기](concept.md) · [이전 챕터](../02-query-aggregate-join/practice.md) · [다음 챕터](../04-preprocessing/practice.md)

## 시작 코드

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("study/data/customers.csv")
```

## 문제

1. 사용량 `usage_gb`의 평균, 중앙값, 결측 수를 각각 계산하세요.
2. 요금제별 고객 수를 그려 `ax_count`에 저장하세요.
3. 지역별 `usage_gb` 분포를 박스플롯으로 그려 `ax_box`에 저장하세요. 어떤 지역의 중앙값이 높아 보이는지 한 문장으로 적으세요.
4. `tenure`, `monthly_fee`, `usage_gb`, `tickets`의 상관행렬 `corr_table`을 구하고 히트맵을 그리세요.

## 확인 기준

- `ax_count`의 x축 범주는 3개입니다.
- 상관행렬은 4×4이며 대각선은 모두 1입니다.
- 해석할 때 중앙값 비교와 인과관계 주장을 구분합니다.

## 문제 풀이와 코드 리뷰

먼저 위의 시작 코드를 실행하세요. 각 문제의 코드를 별도 셀에서 실행하면 결과를 비교하기 쉬워요.

### 1번 · 사용량의 평균, 중앙값, 결측 수

```python
usage = df["usage_gb"]

mean_usage = usage.mean()
median_usage = usage.median()
missing_usage = usage.isna().sum()

print(f"평균: {mean_usage:.2f} GB")
print(f"중앙값: {median_usage:.2f} GB")
print(f"결측 수: {missing_usage}개")
```

1. `df["usage_gb"]`로 사용량 한 열을 꺼내 `usage`에 담아요.
2. `mean()`은 기록된 값을 더해서 기록된 개수로 나눠요. `median()`은 기록된 값을 작은 순서로 두었을 때 중앙에 해당하는 값을 구해요.
3. `isna()`는 빈칸을 `True`로 표시해요. 그 뒤에 `sum()`을 붙이면 `True`가 몇 개인지 셀 수 있어요.
4. `print(f"...")`는 글과 결과를 함께 보여줘요. `:.2f`는 **화면에 소수점 둘째 자리까지** 표시하는 옵션이에요.

**결과:** 평균 **35.81GB**, 중앙값 **34.08GB**, 결측 **11개**예요. 전체 244행 중 233행에 값이 있으므로 `244 - 233 = 11`로도 확인할 수 있어요.

### 2번 · 요금제별 고객 수 막대그래프

```python
ax_count = sns.countplot(data=df, x="plan")
```

1. `data=df`는 고객 표를 사용하라는 뜻이에요.
2. `x="plan"`은 가로축에 요금제 이름을 놓으라는 뜻이에요. `countplot()`이 각 요금제가 나온 횟수를 세어 막대 높이로 표시해요.
3. 함수가 돌려준 그래프 칸을 문제에서 지정한 `ax_count`에 담아요. 이 값으로 나중에 제목이나 축 이름을 바꿀 수 있어요.

**결과:** 막대는 **Basic 120행, Plus 83행, Premium 41행**이에요. 여기서는 원본 표를 그대로 사용하므로 표의 행을 기준으로 셉니다.

### 3번 · 지역별 사용량 박스플롯과 중앙값

```python
ax_box = sns.boxplot(data=df, x="region", y="usage_gb")
```

1. `data=df`로 고객 표를 사용해요.
2. `x="region"`으로 지역별 상자를 만들고, `y="usage_gb"`로 세로축에 사용량을 놓아요.
3. 그린 그래프 칸을 `ax_box`에 담아요. 중앙값을 비교할 때는 **상자 안쪽의 가로선** 높이를 봐요.

**해석 한 문장:** 박스 안의 중앙값 선을 비교하면 **West 지역의 사용량 중앙값이 36.77GB로 가장 높습니다.**

그래프에서 차이가 잘 보이지 않을 때는 아래 코드로 값을 확인할 수 있어요. `groupby("region")`은 지역별로 묶고, `["usage_gb"].median()`은 묶음마다 사용량의 중앙값을 구합니다. `ascending=False`는 높은 값이 먼저 오게 해요.

```python
print(df.groupby("region")["usage_gb"].median().sort_values(ascending=False))
```

### 4번 · 상관행렬 계산과 히트맵

```python
corr_table = df[["tenure", "monthly_fee", "usage_gb", "tickets"]].corr()
sns.heatmap(corr_table, annot=True, fmt=".2f", vmin=-1, vmax=1, cmap="vlag")
```

1. `df[[...]]`에서 문제의 숫자 열 네 개를 순서대로 고르고, `corr()`로 두 열씩 비교한 상관계수를 계산해요. 계산된 표는 `corr_table`에 담습니다.
2. `sns.heatmap(corr_table, ...)`이 그 숫자 표를 색으로 표현해요. `annot=True`는 칸 안에 숫자를 쓰고, `fmt=".2f"`는 소수 둘째 자리까지 보여줘요.
3. `vmin=-1, vmax=1`은 색 범위를 정하고, `cmap="vlag"`는 양수와 음수를 서로 다른 계열의 색으로 표현하는 팔레트예요.

**결과 읽기:** 표는 **4행 × 4열**이고, 대각선은 같은 열끼리 비교한 값이라 **1.00**이에요. 대각선 밖에서 `monthly_fee`와 `usage_gb`가 만나는 칸은 **0.50**이에요. 이 데이터에서는 두 값이 함께 커지는 경향이 보인다고 해석할 수 있어요.
