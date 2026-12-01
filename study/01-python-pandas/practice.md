# 01. Python·NumPy와 CSV · 실습

[전체 목차](../README.md) · [개념 보기](concept.md) · [다음 챕터](../02-query-aggregate-join/practice.md)

## 시작 코드

AICE 폴더에서 JupyterLab을 열고 그 위치에 새 노트북을 만듭니다. 아래 셀을 먼저 실행하세요.

```python
from pathlib import Path
import numpy as np
import pandas as pd

data_dir = Path("study/data")
df = pd.read_csv(data_dir / "customers.csv")
```

## 문제

1. 배열 `[5, 10, 15, 20]`을 만들고 각 원소에 3을 더한 결과를 `adjusted`에 저장하세요.
2. CSV의 행 수와 열 수를 튜플 `dimensions`에 저장하세요.
3. `customer_id`와 `monthly_fee`만 골라 처음 5행을 `preview`에 저장하세요.
4. 전체 열의 자료형을 `column_types`에 저장하세요. `df.info()`를 별도로 실행해 두 출력의 차이를 확인하세요.

## 확인 기준

- `adjusted`는 NumPy 배열이며 마지막 값은 23입니다.
- `dimensions`는 `(244, 10)`입니다.
- `preview`는 5행 × 2열의 DataFrame입니다.
- 새 커널에서 첫 셀부터 실행해도 같은 결과를 얻습니다.

## 문제 풀이와 코드 리뷰

### 1번 · 배열의 각 원소에 3 더하기

```python
numbers = np.array([5, 10, 15, 20])
adjusted = numbers + 3
print(adjusted)
```

1. `np.array(...)`로 Python 리스트를 NumPy 배열로 만들고 `numbers`에 저장해요.
2. `numbers + 3`은 원소마다 3을 더해요. 새 배열을 `adjusted`에 저장해도 원래 배열의 값은 그대로예요.
3. `print(adjusted)`는 `[ 8 13 18 23]`을 보여줘요.

### 2번 · 행 수와 열 수 저장하기

```python
dimensions = df.shape
print(dimensions)
```

1. `df.shape`는 표의 크기를 `(행 수, 열 수)` 순서로 돌려줘요. 이 튜플을 `dimensions`에 저장합니다.
2. `print(dimensions)`를 실행하면 `(244, 10)`이 표시돼요.

### 3번 · 두 열에서 처음 5행 가져오기

```python
preview = df[["customer_id", "monthly_fee"]].head(5)
print(preview)
```

1. 안쪽 대괄호 `["customer_id", "monthly_fee"]`는 가져올 열 이름 목록이에요.
2. `df[...]`로 그 두 열을 고른 뒤 `.head(5)`로 처음 5행을 잘라 `preview`에 저장해요.
3. `print(preview)`의 결과는 5행 × 2열이에요. 첫 번째 고객의 월 요금이 비어 있어 결과에도 `NaN`이 보여요.

### 4번 · 열별 자료형과 표 전체의 상태 살펴보기

```python
column_types = df.dtypes
print(column_types)
```

1. `df.dtypes`는 열 이름과 자료형을 담은 Series를 돌려줘요. 그 목록을 `column_types`에 저장합니다.
2. `print(column_types)`로 목록을 출력해요. 월 요금은 소수점이 있는 숫자형인 `float64`로 보여요.

아래는 별도 셀에서 실행해요.

```python
df.info()
```

`df.info()`는 표 크기, 열별 자료형, 값이 있는 행 수, 메모리 요약을 출력하고 `None`을 반환해요. `monthly_fee`에서 `231 non-null`이 표시되므로 전체 244행 중 월 요금이 비어 있는 행은 **13개**예요.
