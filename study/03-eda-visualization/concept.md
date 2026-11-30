# 03. 탐색·통계·시각화 · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [이전 챕터](../02-query-aggregate-join/concept.md) · [다음 챕터](../04-preprocessing/concept.md)

## 질문에 맞는 통계와 그래프

수치형 열은 크기와 분포를, 범주형 열은 빈도를 먼저 확인합니다. 같은 평균을 가진 두 집단도 분포와 결측치 수는 다를 수 있습니다.

| 질문 | 도구 | 해석 |
| --- | --- | --- |
| 사용량은 어느 구간에 많은가? | `histplot` | 구간별 빈도 |
| 어느 요금제가 많은가? | `countplot` | 범주별 행 수 |
| 지역에 따라 사용량 분포가 다른가? | `boxplot` | 중앙값, 사분위 범위, 극단값 |
| 두 수치가 함께 움직이는가? | `scatterplot`, `corr` | 선형 관계 정도와 점의 분포 |

## 실행 예제

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("study/data/customers.csv")
values = df[["tenure", "monthly_fee", "usage_gb"]]
print(values.describe().round(2))
corr = values.corr()
sns.heatmap(corr, annot=True, vmin=-1, vmax=1, cmap="vlag")
plt.title("Pearson correlation")
plt.show()
```

상관계수가 높아도 한 변수가 다른 변수를 일으킨다는 결론은 내릴 수 없습니다. 열을 골라 `corr()`를 계산하면 ID나 정답 열이 의도치 않게 들어가는 일을 줄일 수 있습니다.
