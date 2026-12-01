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

### Python에서 표를 불러올 때 쓰는 이름

- **CSV**는 Comma-Separated Values의 줄임말로, 값을 쉼표로 구분한 파일 형식입니다. **.csv**는 그 형식을 표시하는 파일 이름의 확장자예요.
- `import pandas as pd`는 Pandas를 `pd`라는 별명으로 부르겠다는 뜻이고, `import numpy as np`는 NumPy를 `np`라고 부르겠다는 뜻이에요.
- `df`는 DataFrame의 줄임말로 흔히 쓰는 변수 이름이에요. `df = pd.read_csv(...)`는 CSV를 표로 읽고, 그 표를 `df`라는 이름으로 다시 사용할 수 있게 담는 코드입니다.

### 1. 셀을 바꾸면 다시 실행하기

첫 셀에 `fee = 30`, 다음 셀에 `print(fee * 2)`를 적고 순서대로 실행하면 `60`이 나옵니다. 첫 셀을 `fee = 50`으로 바꾼 뒤 두 번째 셀만 실행해도 `60`이 나옵니다. 첫 셀을 다시 실행하면 커널이 새 값 `50`을 기억하므로 두 번째 셀의 결과가 `100`으로 바뀝니다. 커널을 재시작하면 기억하던 변수들이 사라지므로 CSV 읽기 셀부터 실행하세요.

### 2. CSV 경로와 NumPy 배열

`study/data/customers.csv`는 현재 작업 폴더 아래의 `study` → `data` → `customers.csv`를 뜻합니다. 파일을 못 찾으면 `Path.cwd()`로 기준 폴더를 확인하세요. 이 교재에서는 `study`가 보이는 AICE 폴더 최상위에서 노트북을 만듭니다.

Python 리스트끼리 `+`를 쓰면 이어 붙습니다. NumPy 배열에 숫자 하나를 더하면 **모든 원소에 각각** 더해집니다. `np.array([2, 4, 6]) + 10`은 `[12, 14, 16]`을 뜻합니다.

### 3. 행과 열을 선택하고 결과 확인하기

| 코드 | 뜻 |
| --- | --- |
| `df.shape` | `(행 수, 열 수)` 튜플을 가져와요. 튜플은 순서가 있는 값 묶음이에요. |
| `df["monthly_fee"]` | 월 요금 한 열을 Series로 가져와요. |
| `df[["region", "plan"]].head(2)` | 두 열을 골라 현재 순서에서 처음 2행을 표로 가져와요. |

`NaN`은 데이터에 값이 비어 있다는 표시예요. `df["monthly_fee"].isna()`는 월 요금이 비어 있는 행마다 `True`를 만들고, `.sum()`을 이어 쓰면 빈 행의 수를 셀 수 있어요.

### 4. `dtypes`와 `info()`의 차이

선생님이 “24명”이라고 **말하면** 그 자리에서 들을 수 있습니다. “24명”이라고 적힌 **종이를 건네주면** 나중에 다시 꺼낼 수 있습니다. `info()`는 표의 요약을 화면에 보여주는 쪽이고, `dtypes`는 열별 자료형 목록을 돌려줘 변수에 담을 수 있는 쪽입니다.

| 표현 | 화면에서 확인하는 것 | 변수에 담기는 것 |
| --- | --- | --- |
| `types = df.dtypes` | `print(types)`를 실행하면 열별 자료형을 볼 수 있음 | 열 이름과 자료형이 담긴 Series |
| `summary = df.info()` | 실행하자마자 행·열 수, 결측이 아닌 값의 개수, 자료형, 메모리 요약이 표시됨 | `None` |

```python
types = df.dtypes
print(types["tenure"])  # 일반적으로 int64
df.info()
```

표가 5행이고 어느 열에 `4 non-null`이 표시되면 **4행에 값이 있고 1행이 비어 있다**는 뜻입니다. `dtypes`와 `shape`는 표가 가진 속성이므로 괄호 없이 읽어요. `info()`와 `head()`는 행동을 시키는 메서드라 괄호를 붙여 호출해요. 예를 들어 `head(2)`의 `2`는 몇 행을 가져올지 알려주는 값이에요.
