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
