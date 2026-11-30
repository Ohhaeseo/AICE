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
