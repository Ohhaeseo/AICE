# 04. 전처리와 데이터 누수 · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [이전 챕터](../03-eda-visualization/concept.md) · [다음 챕터](../05-machine-learning/concept.md)

## 데이터 정리와 학습되는 변환

ID 중복 제거처럼 규칙이 정해진 작업과, 중앙값·평균·범주를 데이터에서 배우는 작업을 구별합니다. 학습되는 변환은 데이터 분할 후 학습 세트에 `fit`하고, 평가 세트에는 그대로 `transform`합니다.

| 상황 | 선택지 | 점검할 것 |
| --- | --- | --- |
| 비어 있는 수치 | `SimpleImputer(strategy="median")` | 학습 세트 중앙값 사용 |
| 명목 범주 | `OneHotEncoder(handle_unknown="ignore")` | 평가 시 새 범주 처리 |
| 크기가 다른 수치 | `StandardScaler()` | 분할 전에 전체 평균을 사용하지 않기 |
| 이상치 | IQR, 도메인 기준 | 컷오프를 계산한 데이터와 삭제 조건 확인 |

IQR은 Q3 − Q1입니다. 일반적인 탐색 기준은 Q1 − 1.5×IQR과 Q3 + 1.5×IQR입니다. 삭제를 지시받았을 때는 경계 포함 여부를 읽으세요.

## 실행 예제

```python
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

df = pd.read_csv("study/data/customers.csv").drop_duplicates("customer_id")
X = df[["monthly_fee", "usage_gb", "plan"]]
y = df["churn"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
prep = ColumnTransformer([
    ("num", make_pipeline(SimpleImputer(strategy="median"), StandardScaler()),
     ["monthly_fee", "usage_gb"]),
    ("cat", OneHotEncoder(handle_unknown="ignore", sparse_output=False), ["plan"]),
])
train_ready = prep.fit_transform(X_train)
test_ready = prep.transform(X_test)
print(train_ready.shape, test_ready.shape)
```

[scikit-learn 데이터 누수 가이드](https://scikit-learn.org/stable/common_pitfalls.html)
