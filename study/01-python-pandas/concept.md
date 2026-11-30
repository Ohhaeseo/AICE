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
