# 05. 머신러닝 분류·회귀 · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [이전 챕터](../04-preprocessing/concept.md) · [다음 챕터](../06-keras/concept.md)

## 예측 대상이 모델과 지표를 정한다

분류는 범주를, 회귀는 수치를 예측합니다. `churn`은 이탈 여부, `next_bill`은 다음 달 청구액입니다. 예측 시점에 모르는 두 결과 열은 모두 입력에서 제외합니다.

| 종류 | 베이스라인 | 학습 모델 예시 | 지표 |
| --- | --- | --- | --- |
| 이진 분류 | 가장 잦은 클래스 | LogisticRegression, DecisionTree, RandomForest | Accuracy, Precision, Recall, F1 |
| 회귀 | 학습 타깃 평균 | LinearRegression, RandomForestRegressor | MAE, RMSE, R² |

Precision은 양성 예측 중 맞힌 비율이고 Recall은 실제 양성 중 찾아낸 비율입니다. MAE와 RMSE는 타깃과 단위가 같습니다. RMSE는 큰 오차에 더 민감합니다.

## 실행 예제

```python
import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

df = pd.read_csv("study/data/customers.csv").drop_duplicates("customer_id")
X = df[["tenure", "monthly_fee", "usage_gb", "tickets", "autopay"]]
y = df["churn"]
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
baseline = DummyClassifier(strategy="most_frequent").fit(X_train, y_train)
model = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                      LogisticRegression(max_iter=500))
model.fit(X_train, y_train)
pred = model.predict(X_test)
print("baseline", baseline.score(X_test, y_test))
print("model", accuracy_score(y_test, pred), f1_score(y_test, pred, zero_division=0))
```

회귀로 바꿀 때는 `y = df["next_bill"]`로 설정하고 연속 타깃에 `stratify=y`를 사용하지 않습니다. 모델은 `LinearRegression()`, 기준선은 `DummyRegressor(strategy="mean")`로 잡습니다.

[scikit-learn 시작 가이드](https://scikit-learn.org/stable/getting_started.html)
