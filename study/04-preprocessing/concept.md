# 04. 전처리와 데이터 누수 · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [이전 챕터](../03-eda-visualization/concept.md) · [다음 챕터](../05-machine-learning/concept.md)

## 1. 전처리는 왜 하나요?

3일차에는 `isna().sum()`으로 **어디가 비어 있는지** 봤어요. 전처리는 그다음 단계예요. 같은 기록이 반복됐는지 확인하고, 숫자로 읽어야 할 값의 자료형을 맞추고, 모델이 사용할 수 있도록 빈칸과 범주를 처리합니다.

| 만난 상황 | 먼저 물어볼 것 | 떠올릴 도구 |
| --- | --- | --- |
| 여러 행에 같은 ID가 있다 | 이 표에서 한 ID가 한 행이어야 하나? | `duplicated()`, `drop_duplicates()` |
| 중간에 빈칸이 있다 | 빈 행을 빼야 하나, 특정 값으로 채워야 하나? | `isna()`, `dropna()`, `fillna()`, `SimpleImputer` |
| 어떤 값이 유난히 크거나 작다 | 찾기만 하나, 처리까지 하나? 어떤 범위를 쓰나? | `quantile()`, IQR, 조건식 |
| 숫자처럼 보이는데 문자열이다 | 숫자로 바꾸고 실패한 값은 어떻게 처리하나? | `pd.to_numeric()` |
| 도시처럼 순서 없는 이름이 있다 | 모델이 범주를 숫자 입력으로 읽으려면? | `OneHotEncoder` |

시험 지문에서 **확인·저장·삭제·대치·변환** 중 무엇을 요구하는지 먼저 찾으세요. 같은 빈칸도 ‘몇 개인지 확인’과 ‘중앙값으로 채우기’는 실행하는 코드가 달라요.

> **약속 · 표시 읽는 법** — 아래에서 **관례**는 널리 쓰는 기준, **기본값**은 옵션을 생략했을 때의 동작, **지문 지정값**은 그 문제에서 따라야 할 값이에요. 기준이나 값이 지문에 적혀 있으면 그 값을 사용하세요.

## 2. 중복과 결측은 어떻게 다를까요?

**중복**은 같은 기준으로 행이 여러 번 나오는 것이고, **결측**은 행 안에서 어떤 값이 비어 있는 것이에요. 예를 들어 A01에 같은 구매가 두 번 기록된 것과 A02의 가격이 비어 있는 건 서로 다른 문제입니다.

```python
import pandas as pd

people = pd.DataFrame({
    "member_id": ["A01", "A01", "A02", "A03"],
    "price": [30, 30, None, 50],
})

print(people.duplicated(subset="member_id").tolist())
members = people.drop_duplicates(subset="member_id", keep="first")
print(members.isna().sum())
print(members["member_id"].is_unique)
```

- `subset="member_id"`는 중복을 판단할 때 ID 열을 기준으로 보라는 뜻이에요. 기준을 생략하면 전체 열의 값이 같은 행을 찾습니다.
- `keep="first"`는 같은 ID가 여러 번 나온 묶음에서 현재 행 순서의 첫 기록을 남겨요. 지문이 마지막 기록을 남기라고 하면 `keep="last"`를 사용합니다.
- `duplicated()`는 참·거짓 표시를 돌려주고, `drop_duplicates()`는 중복을 제거한 표를 돌려줘요. 위 예시는 새 표인 `members`에 담았으므로 원본 `people`로도 다시 확인할 수 있어요.
- `isna().sum()`은 열별 빈칸 수를 세고, `is_unique`는 같은 값이 있는지 확인해요. 위 예시에는 ID가 세 종류이고, 중복을 정리한 뒤에도 가격 빈칸이 한 개 남습니다.

빈칸을 제외하라는 지문에는 `members.dropna(subset=["price"])`를 쓸 수 있어요. 특정 값으로 채우라고 하면 `members["price"].fillna(채울_값)`을 사용합니다. 모델의 입력에 쓸 **중앙값·평균 같은 대치 기준**은 데이터를 나눈 다음 학습 세트에서만 계산해요. `0`은 기록된 숫자이고, 빈칸 표시인 `NaN`과 뜻이 달라요. [Pandas 중복 제거 문서](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.drop_duplicates.html)

> **약속 · Pandas의 삭제 기본값** — `drop_duplicates()`는 기본적으로 전체 열이 같은지 보고 첫 행을 남겨요. ‘ID 기준’이라면 `subset`을, ‘마지막 기록 유지’라면 `keep="last"`를 명시하세요. `dropna()`는 기본적으로 한 칸이라도 비어 있는 행을 빼요. 특정 열의 빈칸만 기준으로 삼으려면 `subset=["열 이름"]`을 넣어요. [Pandas dropna 문서](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.dropna.html)

### 자료형과 새 열 만들기

CSV에 `"120"`처럼 문자가 섞여 들어오면 `pd.to_numeric()`으로 숫자로 바꿀 수 있어요. 아래 예제의 `errors="coerce"`는 `"미입력"`처럼 바꿀 수 없는 값을 결측으로 표시합니다. 변환 전후로 결측치가 늘었는지 확인하세요. 두 열의 차이처럼 기존 열에서 계산해 만든 열은 **파생변수**라고 해요.

```python
records = pd.DataFrame({"current": ["120", "미입력"], "previous": [100, 90]})
records["current"] = pd.to_numeric(records["current"], errors="coerce")
records["change"] = records["current"] - records["previous"]
print(records)
```

> **약속 · 숫자 변환에 실패하면** — `pd.to_numeric()`의 기본인 `errors="raise"`는 변환할 수 없는 값에서 오류를 내요. `errors="coerce"`는 그 자리를 결측값으로 바꿔요. ‘변환할 수 없는 값을 결측으로 처리’라는 지문에서 쓰고, 변환 후 결측 수도 다시 확인하세요. [Pandas to_numeric 문서](https://pandas.pydata.org/docs/reference/api/pandas.to_numeric.html)

## 3. IQR로 이상치 후보 찾아내기

3일차 박스플롯에서 **상자 아래가 Q1(25% 지점)**, **상자 위가 Q3(75% 지점)**이었어요. 두 값의 차이인 `IQR = Q3 - Q1`은 가운데 절반이 얼마나 퍼졌는지 나타냅니다.

> **약속 · 1.5는 널리 쓰는 관례예요** — 상자 바로 밖에는 흔한 값도 있어서, Tukey 방식은 **상자 길이의 한 배 반만큼** 양쪽에 여유를 둬요. `1.5`는 이 방식이 널리 사용하는 배수예요. 작은 배수는 범위를 좁혀 후보를 늘리고, 큰 배수는 범위를 넓혀 후보를 줄일 수 있어요. 이 교재에서는 일반적인 IQR 기준으로 `1.5`를 쓰고, 지문이 `3 × IQR`처럼 배수를 정하면 그 숫자를 써요. [NIST 박스플롯 기준](https://itl.nist.gov/div898/software/dataplot/refman1/auxillar/boxplot.htm)
>
> 예를 들어 Q1이 12, Q3가 16이면 IQR은 4예요. 배수가 `1`일 때 위 경계는 20, `1.5`일 때 22, `3`일 때 28이에요. 같은 `21`도 첫 기준에서는 밖이고 나머지 두 기준에서는 안쪽이에요.

| 계산 | 예시 `10, 12, 14, 16, 100` |
| --- | --- |
| `Q1`과 `Q3` | `12`, `16` |
| `IQR = Q3 - Q1` | `4` |
| 아래 경계 `Q1 - 1.5 × IQR` | `6` |
| 위 경계 `Q3 + 1.5 × IQR` | `22` |

이 기준에서 **6보다 작거나 22보다 큰 값**을 경계 바깥이라고 해요. 따라서 `100`이 이상치 후보예요. 경계와 **같은 값**까지 넣을지는 지문을 확인하세요. 보통 ‘경계 바깥’은 `<`와 `>`를 씁니다.

> **약속 · 분위수 입력과 경계 포함** — Pandas에 25%는 소수로 바꿔 `0.25`로 넘겨요. 지점이 두 데이터 값 사이에 오면 `quantile()`의 기본인 선형 보간이 사이 값을 계산해요. 예를 들어 `[10, 20]`의 25% 지점은 `12.5`예요. ‘경계 바깥’은 `<`·`>`, ‘경계 포함’은 `<=`·`>=`예요. 비교할 때는 반올림 전 경계값을 사용하고, 표시할 때만 자리수를 조절하세요. [Pandas 분위수 문서](https://pandas.pydata.org/docs/reference/api/pandas.Series.quantile.html)

```python
scores = pd.Series([10, 12, 14, 16, 100, None])
q1 = scores.quantile(0.25)
q3 = scores.quantile(0.75)
spread = q3 - q1
lower = q1 - 1.5 * spread
upper = q3 + 1.5 * spread

outside = scores.notna() & ((scores < lower) | (scores > upper))
print(scores[outside].tolist())  # [100.0]
```

`quantile()`은 비어 있는 값을 제외해 지점을 계산해요. `|`는 아래 경계보다 작거나 위 경계보다 큰 **두 조건 중 하나**를 만족하는 위치를 찾습니다. 이상치 후보를 구하는 코드는 원본을 바꾸지 않아요. 실제로 큰 값이 정당한 기록일 수도 있으므로 삭제 여부는 문제 지시나 분석 기준으로 정합니다. [Pandas 분위수 문서](https://pandas.pydata.org/docs/reference/api/pandas.Series.quantile.html)

## 4. X와 y, 학습 세트와 평가 세트

- **`X`는 모델에 줄 입력 표**예요. 예를 들어 주문 횟수와 회원 유형을 보고 다음 행동을 예측한다면, 주문 횟수와 회원 유형이 `X`에 들어갑니다.
- **`y`는 맞히고 싶은 정답**이에요. ‘다음 달에 다시 주문했는가’를 맞히면 그 여부가 `y`예요. `X = data[["주문횟수", "회원유형"]]`처럼 여러 입력 열을 표로 꺼내고, `y = data["재주문"]`처럼 정답 열 하나를 Series로 꺼내는 경우가 많아요.
- **학습 세트**는 모델과 전처리가 기준을 배우는 연습용 자료예요. **평가 세트**는 그 기준을 처음 보는 자료에 적용해 얼마나 잘하는지 확인하는 자료예요.

```python
from sklearn.model_selection import train_test_split

orders = pd.DataFrame({"visits": [1, 2, 3, 4, 5, 6, 7, 8]})
returned = pd.Series([0, 0, 0, 0, 1, 1, 1, 1])
learn_x, check_x, learn_y, check_y = train_test_split(
    orders, returned, test_size=0.25, random_state=7, stratify=returned
)
print(learn_x.shape, check_x.shape)
print(check_y.value_counts().to_dict())  # 두 종류가 한 행씩
```

| 옵션 | 읽는 법 |
| --- | --- |
| `test_size=0.25` | 전체 중 25%를 평가용으로 떼어요. |
| `random_state=7` | 같은 데이터와 조건에서 분할을 재현할 수 있도록 시드를 고정해요. 시험에서는 지정 숫자를 사용해요. |
| `stratify=returned` | 0과 1 같은 클래스의 비율이 학습·평가에 비슷하게 들어가도록 나눠요. |
| 반환 순서 | 입력 학습, 입력 평가, 정답 학습, 정답 평가예요. `X`와 `y`를 함께 전달하면 같은 행끼리 맞춰서 나뉩니다. |

> **약속 · 25%와 42는 역할이 달라요** — scikit-learn은 학습·평가 크기를 둘 다 생략하면 평가에 25%를 배정해요. 교재에서 쓰는 `42`나 위 예시의 `7`은 분할을 다시 재현하기 위해 선택한 시드예요. 지문에 비율과 시드가 적혀 있으면 그대로 넣으세요. `stratify`의 기본값은 `None`이라 계층 분할을 요구하면 정답 열을 `stratify=y`로 직접 전달해야 해요. [scikit-learn 데이터 분할 문서](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html)

## 5. 먼저 배우고, 같은 규칙으로 바꾸기

시험에 비유하면 **연습 문제로 풀이 규칙을 정하고, 실제 시험 문제에는 이미 정한 풀이를 적용**하는 것과 같아요. 평가 데이터의 중앙값이나 범주를 먼저 참고해 기준을 정하면, 평가에 쓸 정보를 미리 들여다보는 **데이터 누수**가 됩니다.

| 코드 | 의미 | 적용할 대상 |
| --- | --- | --- |
| `fit(...)` | 중앙값이나 어떤 범주가 있는지 기억해요. | 학습 |
| `transform(...)` | 기억한 기준으로 값을 바꿔요. | 학습 또는 평가 |
| `fit_transform(...)` | 기준을 배우고 그 자료를 바로 바꿔요. | 학습 |

> **약속 · 모델 평가에서 지킬 순서** — 전체 데이터를 먼저 나눈 뒤, 중앙값·범주·평균처럼 데이터에서 정하는 기준은 학습 세트에서만 `fit`해요. 학습 세트는 `fit_transform()`으로 한 번에 처리할 수 있고, 평가 세트에는 같은 변환기의 `transform()`만 사용해요. [scikit-learn 데이터 누수 안내](https://scikit-learn.org/stable/common_pitfalls.html)

### 숫자 빈칸은 대치, 순서 없는 범주는 원-핫

- **대치**는 빈칸을 다른 값으로 채우는 거예요. `SimpleImputer(strategy="median")`은 학습 자료에서 각 수치형 열의 중앙값을 구해 기억해요. 학습 값이 `10, 20, 빈칸`이라면 평가 자료에 `100`이 들어 있어도 빈칸을 채우는 기준은 `15`입니다.
- **원-핫 인코딩**은 범주 하나마다 열을 만들고, 해당하면 `1`, 해당하지 않으면 `0`을 넣어요. 학습에서 `A`와 `B`를 봤다면 두 열을 만들고, `B`는 `[0, 1]`이에요. `handle_unknown="ignore"`를 쓰면 평가 중 처음 보는 `C`는 학습 때 만든 열에서 모두 0이 돼요. `sparse_output=False`를 쓰면 결과가 일반 배열로 나와요.
- **표준화**는 값의 단위를 맞추는 또 다른 변환이에요. 예를 들어 `StandardScaler`는 열마다 학습 평균을 빼고 학습 표준편차로 나눠요. 지문에서 요구할 때 다른 전처리와 함께 적용합니다.

> **약속 · 생략하면 달라지는 대치·인코딩 옵션** — `SimpleImputer()`의 기본값은 평균(`strategy="mean"`)이에요. ‘중앙값 대치’라면 `strategy="median"`을 적어야 해요. `OneHotEncoder()`는 기본적으로 새 범주에서 오류를 내고(`handle_unknown="error"`), 0이 많은 결과를 압축한 희소 형식을 돌려줘요(`sparse_output=True`). 새 범주를 허용하거나 일반 배열이 필요하면 각각 `handle_unknown="ignore"`, `sparse_output=False`를 적어요. [SimpleImputer 문서](https://scikit-learn.org/stable/modules/generated/sklearn.impute.SimpleImputer.html) · [OneHotEncoder 문서](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html)

### 열마다 다른 작업을 적용하기

`ColumnTransformer`는 **어떤 열에 어떤 도구를 쓸지 적는 작업 목록**이에요. 각 항목을 `(작업 이름, 변환기, 대상 열 목록)` 순서로 씁니다. 아래 예시에서는 `score` 열에 대치, `team` 열에 원-핫 인코딩을 적용해요.

```python
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

demo_train = pd.DataFrame({"score": [10, 20, None], "team": ["A", "B", "A"]})
demo_test = pd.DataFrame({"score": [None, 100], "team": ["C", "B"]})
recipe = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), ["score"]),
    ("names", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["team"]),
])

train_array = recipe.fit_transform(demo_train)
test_array = recipe.transform(demo_test)
print(recipe.get_feature_names_out())
print(test_array)
```

출력 열은 숫자 하나, 원-핫 두 개로 **3열**이에요. 평가 첫 행은 `[15, 0, 0]`입니다. 빈칸은 학습 중앙값 15로 채우고, 새 범주 C에는 학습에서 배운 A·B 어느 열에도 1을 주지 않아요. `get_feature_names_out()`으로 변환된 열의 이름과 순서를 확인할 수 있어요. [scikit-learn 데이터 누수 안내](https://scikit-learn.org/stable/common_pitfalls.html) · [OneHotEncoder 문서](https://scikit-learn.org/stable/modules/generated/sklearn.preprocessing.OneHotEncoder.html)

## 시험 지시문을 실행 순서로 바꾸기

**기록 점검 → X와 y 선택 → 학습·평가 분할 → 학습에서만 fit → 두 세트에 같은 변환 → 행·열 수와 결측 확인.** 이상치 후보를 찾는 탐색 문제와 모델에 적용할 변환 규칙을 학습하는 문제를 지문의 목적에 맞게 처리하세요.
