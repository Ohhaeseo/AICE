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
2. `usage_gb`의 Q1, Q3와 두 IQR 경계를 계산하세요. 경계 바깥 행을 `outliers`에 저장하고 원본 표는 그대로 두세요.
3. 중복 제거 데이터에서 `monthly_fee`, `usage_gb`, `region`을 입력으로, `churn`을 타깃으로 선택하세요. `random_state=42`, 평가 비율 25%, 계층 표본추출로 분할하세요.
4. 수치형 입력은 중앙값으로, 지역은 원-핫 인코딩으로 변환하세요. 학습과 평가 결과를 각각 `train_ready`, `test_ready`에 저장하고 열 수를 비교하세요.

## 확인 기준

- 중복 제거 후 240행이며 고객 ID가 모두 고유합니다.
- 학습 180행, 평가 60행입니다. 두 변환 결과는 열 수가 같습니다.
- 수치형 두 열의 변환 결과에 결측치가 없습니다. 평가 세트에서 `fit`이나 `fit_transform`을 호출하지 않습니다.
