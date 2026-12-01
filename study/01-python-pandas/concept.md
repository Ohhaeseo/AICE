# 01. Python·NumPy와 CSV · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [다음 챕터](../02-query-aggregate-join/concept.md)

## 셀의 실행 순서부터 익히기

Jupyter에서 변수는 **커널 메모리**에 살아 있습니다. 위쪽 셀의 코드를 고쳐도 다시 실행하기 전에는 이전 값이 남습니다. 연습을 마치면 커널을 재시작하고 위에서부터 실행하세요.

Python의 리스트는 순서를 가진 값 묶음입니다. NumPy 배열은 같은 형태의 수치 연산을 여러 값에 한 번에 적용하기 좋습니다. Pandas의 DataFrame은 행과 열이 있는 표입니다. 한 열을 `df["열"]`로 선택하면 Series, `df[["열"]]`로 선택하면 열 하나짜리 DataFrame이 됩니다.

| 표현 | 결과 | 시험에서 확인할 점 |
| --- | --- | --- |
| `a.shape` | 배열의 축별 크기 | `(4,)`와 `(4, 1)` 구별 |
| `df.shape` | (행 수, 열 수) | `shape()`처럼 호출하지 않기 |
| `df.head(3)` | 처음 3행 | 정렬 명령이 따로 필요한지 읽기 |
| `df.info()` | 자료형과 결측 여부 요약 출력 | 반환값을 요약 표로 저장하지 않기 |

## 실행 예제

```python
from pathlib import Path
import numpy as np
import pandas as pd

data_dir = Path("study/data")
print(Path.cwd())
df = pd.read_csv(data_dir / "customers.csv")
a = np.array([2, 4, 6, 8])

print(a * 2, a.reshape(2, 2).shape)
print(df.shape)
print(df[["customer_id", "plan"]].head(3))
print(df["monthly_fee"].dtype)
```

`FileNotFoundError`가 나면 먼저 `Path.cwd()`와 파일 위치를 비교하세요. 이 교재는 AICE 폴더에서 JupyterLab을 실행하는 구조입니다.

[판다스 시작 가이드](https://pandas.pydata.org/docs/getting_started/index.html)

## 1일차 대화 복습

### 1. 셀을 바꾸면 다시 실행하기

첫 셀에 `fee = 30`, 다음 셀에 `print(fee * 2)`를 적고 순서대로 실행하면 `60`이 나옵니다. 첫 셀을 `fee = 50`으로 바꾼 뒤 두 번째 셀만 실행해도 `60`이 나옵니다. 첫 셀을 다시 실행하면 커널이 새 값 `50`을 기억하므로 두 번째 셀의 결과가 `100`으로 바뀝니다. 커널을 재시작하면 기억하던 변수들이 사라지므로 CSV 읽기 셀부터 실행하세요.

### 2. CSV 경로와 NumPy 배열

`study/data/customers.csv`는 현재 작업 폴더 아래의 `study` → `data` → `customers.csv`를 뜻합니다. 파일을 못 찾으면 `Path.cwd()`로 기준 폴더를 확인하세요. 이 교재에서는 `study`가 보이는 AICE 폴더 최상위에서 노트북을 만듭니다.

Python 리스트끼리 `+`를 쓰면 이어 붙습니다. NumPy 배열에 숫자 하나를 더하면 **모든 원소에 각각** 더해집니다. `np.array([2, 4, 6]) + 10`은 `[12, 14, 16]`을 뜻합니다. 실습 1번의 `adjusted`는 `[8, 13, 18, 23]`입니다.

### 3. 행과 열을 선택하고 결과 확인하기

| 코드 | 뜻 | 이번 실습에서 확인한 것 |
| --- | --- | --- |
| `df.shape` | `(행 수, 열 수)` 튜플 | `(244, 10)`을 `dimensions`에 저장 |
| `df["monthly_fee"]` | 월 요금 한 열을 Series로 선택 | 열 하나의 값과 행 인덱스 |
| `df[["customer_id", "monthly_fee"]].head(5)` | 두 열을 골라 처음 5행을 DataFrame으로 선택 | `preview`는 5행 × 2열 |

`preview` 첫 행의 `NaN`은 CSV에서 월 요금이 비어 있었다는 뜻입니다. 문제에서 처음 5행을 가져오라고 했으므로 그대로 둡니다.

### 4. `dtypes`와 `info()`의 차이

선생님이 “24명”이라고 **말하면** 그 자리에서 들을 수 있습니다. “24명”이라고 적힌 **종이를 건네주면** 나중에 다시 꺼낼 수 있습니다. `info()`는 표의 요약을 화면에 보여주는 쪽이고, `dtypes`는 열별 자료형 목록을 돌려줘 변수에 담을 수 있는 쪽입니다.

| 표현 | 화면에서 확인하는 것 | 변수에 담기는 것 |
| --- | --- | --- |
| `column_types = df.dtypes` | `print(column_types)`를 실행하면 열별 자료형을 볼 수 있음 | 열 이름과 자료형이 담긴 Series |
| `summary = df.info()` | 실행하자마자 행·열 수, 결측이 아닌 값의 개수, 자료형, 메모리 요약이 표시됨 | `None` |

```python
column_types = df.dtypes
print(column_types["monthly_fee"])  # float64

df.info()  # monthly_fee: 231 non-null
```

`231 non-null`은 **값이 있는 행이 231개**라는 뜻입니다. 전체 244행에서 빼면 월 요금이 비어 있는 행은 **13개**입니다. 이처럼 `dtypes`로는 자료형을 다시 꺼내 쓰고, `info()`로는 표의 상태를 한 번에 살펴볼 수 있습니다.
