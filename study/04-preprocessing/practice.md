# 04. 전처리와 데이터 누수 · 실습

[전체 목차](../README.md) · [개념 보기](concept.md) · [이전 챕터](../03-eda-visualization/practice.md) · [다음 챕터](../05-machine-learning/practice.md)

## 시작 코드

```python
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import OneHotEncoder

df = pd.read_csv("study/data/customers.csv")
```

## 문제

1. `customer_id` 중복 행을 제거해 `clean`을 만들고 남은 결측치 수를 열별로 확인하세요.
2. 원본 `df`에서 `usage_gb`의 Q1, Q3와 두 IQR 경계를 계산하세요. 경계 바깥 행을 `outliers`에 저장하고 원본 표는 그대로 두세요.
3. 중복 제거 데이터에서 `monthly_fee`, `usage_gb`, `region`을 입력으로, `churn`을 타깃으로 선택하세요. `random_state=42`, 평가 비율 25%, 계층 표본추출로 분할하세요.
4. 수치형 입력은 중앙값으로, 지역은 원-핫 인코딩으로 변환하세요. 학습과 평가 결과를 각각 `train_ready`, `test_ready`에 저장하고 열 수를 비교하세요.

## 확인 기준

- 중복 제거 후 240행이며 고객 ID가 모두 고유합니다.
- 학습 180행, 평가 60행입니다. 두 변환 결과는 열 수가 같습니다.
- 수치형 두 열의 변환 결과에 결측치가 없습니다. 평가 세트에서 `fit`이나 `fit_transform`을 호출하지 않습니다.

## 문제 풀이와 코드 리뷰

시작 코드를 실행하고, 문제별 코드를 위에서부터 각각 새 셀에 실행하세요. **2번은 원본 `df`를 사용하고, 3번은 1번에서 만든 `clean`을 사용해요.** 4번은 3번의 분할 결과를 이어받습니다.

### 1번 · 고객 ID 중복 제거와 열별 결측 수

```python
clean = df.drop_duplicates(subset="customer_id", keep="first")
missing_counts = clean.isna().sum()

print("고객 수:", len(clean))
print("고객 ID가 고유한가?:", clean["customer_id"].is_unique)
print(missing_counts)
```

#### 한 줄씩 읽기

| 코드 | 읽는 법 |
| --- | --- |
| `clean = df.drop_duplicates(...)` | `subset="customer_id"`는 같은 ID를 중복으로 보라는 뜻이고, `keep="first"`는 그중 첫 행을 남겨요. 결과는 새 표 `clean`에 담아요. |
| `missing_counts = clean.isna().sum()` | `isna()`가 빈칸에 `True`를 표시하고, `sum()`이 **열별로** 그 개수를 세어요. |
| `print("고객 수:", len(clean))` | `len(clean)`은 중복 제거 후 남은 행 수예요. |
| `print(..., clean["customer_id"].is_unique)` | `is_unique`는 ID를 하나씩 비교해 모두 다르면 `True`를 돌려줘요. |
| `print(missing_counts)` | 열의 이름과 각 열에 남은 빈칸 수를 화면에서 확인해요. |

**결과:** 원본 244행에서 중복 4행을 제거해 **240행**이 남고, 고객 ID의 고유성은 `True`예요. 결측은 `monthly_fee` **13개**, `usage_gb` **11개**이며 다른 열은 모두 0개입니다.

### 2번 · IQR로 경계 밖의 사용량 찾기

```python
usage = df["usage_gb"]
q1 = usage.quantile(0.25)
q3 = usage.quantile(0.75)
iqr = q3 - q1

lower_bound = q1 - 1.5 * iqr
upper_bound = q3 + 1.5 * iqr

is_outlier = usage.notna() & ((usage < lower_bound) | (usage > upper_bound))
outliers = df.loc[is_outlier].copy()

print(f"Q1: {q1:.2f}, Q3: {q3:.2f}, IQR: {iqr:.2f}")
print(f"아래 경계: {lower_bound:.3f}, 위 경계: {upper_bound:.3f}")
print("이상치 후보 수:", len(outliers))
```

#### 한 줄씩 읽기

| 코드 | 읽는 법 |
| --- | --- |
| `usage = df["usage_gb"]` | 원본 표에서 사용량 한 열을 꺼내 짧은 이름으로 저장해요. |
| `q1 = usage.quantile(0.25)` | 기록된 값 중 25% 지점이에요. 박스플롯에서 상자의 아래쪽이에요. |
| `q3 = usage.quantile(0.75)` | 기록된 값 중 75% 지점이에요. 박스플롯에서 상자의 위쪽이에요. |
| `iqr = q3 - q1` | 상자가 얼마나 긴지 구해요. |
| `lower_bound = q1 - 1.5 * iqr` | Q1에서 상자 길이의 한 배 반만큼 아래로 가요. |
| `upper_bound = q3 + 1.5 * iqr` | Q3에서 같은 거리만큼 위로 가요. 이 교재의 IQR 관례 배수는 `1.5`예요. |
| `is_outlier = usage.notna() & (...)` | `notna()`는 사용량이 기록됐는지 확인해요. 괄호 안의 `\|`는 **아래 경계보다 작거나 위 경계보다 큰지** 확인해요. `&`로 두 검사를 모두 통과한 행만 표시합니다. |
| `outliers = df.loc[is_outlier].copy()` | 표시가 참인 고객의 전체 열을 별도 표에 복사해요. 원본 행은 그대로 유지돼요. |
| 마지막 `print(...)` 세 줄 | 첫 줄은 Q1·Q3·IQR, 둘째 줄은 두 경계, 셋째 줄은 후보 행 수를 보여줘요. `:.2f`와 `:.3f`는 출력 자릿수예요. |

**결과:** Q1은 **23.10**, Q3는 **45.27**, IQR은 **22.17**이에요. 경계는 아래 **−10.155GB**, 위 **78.525GB**이며, 경계 바깥에는 **3행**이 있어요.

### 3번 · 입력과 정답을 나누고 학습·평가 세트 만들기

```python
X = clean[["monthly_fee", "usage_gb", "region"]]
y = clean["churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y,
)

print(X_train.shape, X_test.shape)
print("학습 타깃 수:", y_train.value_counts().to_dict())
print("평가 타깃 수:", y_test.value_counts().to_dict())
```

#### 입력과 정답을 만드는 두 줄

| 코드 | 읽는 법 |
| --- | --- |
| `X = clean[["monthly_fee", "usage_gb", "region"]]` | 모델이 참고할 **단서 세 가지**를 240행 × 3열의 표에 담아요. 대괄호 안에 열 이름 **목록**을 넣어 세 열을 한꺼번에 골라요. |
| `y = clean["churn"]` | 모델이 맞힐 **정답 하나**를 Series에 담아요. 이 데이터에서 `0`은 유지, `1`은 이탈이에요. `X`와 `y`의 같은 위치는 같은 고객을 가리켜요. |

예를 들어 단서가 **월 요금 30, 사용량 20GB, West**이고 정답이 **1**이라면, ‘이런 정보를 가진 고객이 이탈했다’는 기록 한 건이에요.

#### 분할 함수의 각 줄

| 코드 | 읽는 법 |
| --- | --- |
| `train_test_split(X, y, ...)` | `X`와 `y`를 함께 넣어요. 한 고객의 단서가 평가로 가면 정답도 함께 평가로 가요. |
| `test_size=0.25` | 전체의 25%인 **60명**을 평가용으로 떼고 나머지 **180명**은 학습에 써요. |
| `random_state=42` | 같은 데이터와 조건으로 다시 실행하면 같은 분할을 얻도록 시드를 고정해요. 여기서는 지문이 지정한 값이 `42`예요. |
| `stratify=y` | `y`를 기준으로 0과 1을 층처럼 나눠 뽑아요. 두 세트에 이탈 비율이 비슷하게 들어가도록 해요. |
| `X_train, X_test, y_train, y_test = ...` | 반환 순서는 **입력 학습 → 입력 평가 → 정답 학습 → 정답 평가**예요. 왼쪽의 변수 네 개가 그 순서대로 자료를 받아요. |

#### 출력 세 줄로 확인하기

1. `print(X_train.shape, X_test.shape)`의 `(180, 3) (60, 3)`은 고객 수만 나뉘고 입력 열 3개는 양쪽에 있다는 뜻이에요.
2. `y_train.value_counts().to_dict()`는 학습 정답을 세어 `{0: 133, 1: 47}`로 보여줘요. `value_counts()`가 세고, `to_dict()`는 결과를 `{값: 개수}` 형식으로 담아요.
3. `y_test.value_counts().to_dict()`는 평가에서도 같은 방식으로 `{0: 45, 1: 15}`를 보여줘요.

**결과:** 입력은 학습 **180행 × 3열**, 평가 **60행 × 3열**이에요. 이탈(1)은 학습에 **47행**, 평가에 **15행** 있어 두 세트 모두 약 25%입니다.

### 4번 · 수치형 중앙값 대치와 지역 원-핫 인코딩

```python
from sklearn.compose import ColumnTransformer

prep = ColumnTransformer([
    ("numbers", SimpleImputer(strategy="median"), ["monthly_fee", "usage_gb"]),
    ("regions", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["region"]),
])

train_ready = prep.fit_transform(X_train)
test_ready = prep.transform(X_test)

print("학습:", train_ready.shape)
print("평가:", test_ready.shape)
print("변환된 열:", prep.get_feature_names_out())
print("변환 뒤 결측:", pd.isna(train_ready).sum(), pd.isna(test_ready).sum())
```

#### 어떤 열에 무엇을 할지 정하기

| 코드 | 읽는 법 |
| --- | --- |
| `from sklearn.compose import ColumnTransformer` | 숫자 열과 지역 열에 다른 도구를 적용할 수 있게 `ColumnTransformer`를 가져와요. |
| `prep = ColumnTransformer([...])` | 전처리 **작업 목록**을 `prep`에 담아요. 각 항목은 **작업 이름 → 도구 → 적용할 열 목록** 순서예요. |
| `("numbers", SimpleImputer(strategy="median"), ...)` | 월 요금과 사용량의 빈칸을 **각 열의 학습 중앙값**으로 채우도록 정해요. 학습용 사용량이 `10, 20, 빈칸`이면 그 열을 채울 값은 `15`예요. |
| `("regions", OneHotEncoder(...), ["region"])` | 지역마다 0 또는 1이 들어갈 열을 만들어요. 지역 열 순서가 East, North, South, West이면 South 고객의 지역 부분은 `[0, 0, 1, 0]`이에요. |
| `handle_unknown="ignore"` | 평가 중 학습에서 보지 못한 지역을 만나면, 배워 둔 지역 열을 유지하고 해당 행에는 지역 열 전부에 0을 넣어요. |
| `sparse_output=False` | 원-핫 결과를 0도 실제 칸에 담긴 일반 숫자 배열로 받는 옵션이에요. |

#### 기준을 배우는 줄과 이미 배운 기준을 쓰는 줄

- **`train_ready = prep.fit_transform(X_train)`** — `fit` 단계에서 학습용 월 요금·사용량의 중앙값과 지역 목록을 기억해요. 이어 `transform` 단계로 학습 데이터를 숫자 배열로 바꿔요.
- **`test_ready = prep.transform(X_test)`** — 평가 입력에는 똑같은 도구와 열 순서를 그대로 사용해요. 학습에서 사용량 빈칸을 `15`로 채우기로 했으면 평가의 사용량 빈칸도 `15`예요. 평가 데이터로 중앙값을 정하면 평가 정보를 미리 쓰는 데이터 누수가 생깁니다.

전처리에는 문제의 단서인 `X_train`과 `X_test`를 전달해요. `y_train`과 `y_test`는 이후에 이탈 여부를 담은 정답으로 사용합니다.

#### 출력 네 줄로 확인하기

| 코드 | 읽는 법 | 확인될 값 |
| --- | --- | --- |
| `print("학습:", train_ready.shape)` | 변환한 학습 배열의 행 수와 열 수를 봐요. | `(180, 6)` |
| `print("평가:", test_ready.shape)` | 평가 배열도 학습 배열과 열 수가 같은지 확인해요. | `(60, 6)` |
| `print("변환된 열:", prep.get_feature_names_out())` | 숫자 배열의 각 열이 어떤 작업에서 나왔는지 이름으로 확인해요. | `numbers__monthly_fee`, `numbers__usage_gb`, `regions__region_East` 등 |
| `print("변환 뒤 결측:", ...)` | `pd.isna(...)`로 두 배열의 빈칸을 표시하고, 각 `.sum()`으로 전체 빈칸 수를 세어요. | `0 0` |

**결과:** 학습 **(180, 6)**, 평가 **(60, 6)**이에요. 수치형 2열과 학습에서 발견한 지역 4종의 원-핫 4열을 합쳐 6열입니다. 두 배열의 결측치는 **0개**예요.
