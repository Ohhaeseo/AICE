# 06. Keras 딥러닝 · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [이전 챕터](../05-machine-learning/concept.md) · [다음 챕터](../07-mock-exam/concept.md)

## 출력층과 손실 함수 짝 맞추기

`compile`에서 최적화 방법과 손실 함수를 지정하고, `fit`으로 가중치를 학습합니다. `predict`는 예측을, `evaluate`는 정답과 비교한 지표를 반환합니다. 평가용 데이터를 학습에 쓰지 않습니다.

| 문제 | 마지막 층 | 손실 함수 | 예측값 처리 |
| --- | --- | --- | --- |
| 이진 분류 | `Dense(1, activation="sigmoid")` | `binary_crossentropy` | 기준값 0.5로 범주 변환 |
| 다중 분류, 정수 라벨 | `Dense(k, activation="softmax")` | `sparse_categorical_crossentropy` | `argmax(axis=1)` |
| 수치 회귀 | `Dense(1)` | `mse` 등 | 연속값 그대로 사용 |

## 실행 예제

```python
import pandas as pd
import tensorflow as tf
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

tf.keras.utils.set_random_seed(42)
df = pd.read_csv("study/data/customers.csv").drop_duplicates("customer_id")
X = df[["tenure", "monthly_fee", "usage_gb", "tickets", "autopay"]]
y = df["churn"].to_numpy(dtype="float32")
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)
prep = make_pipeline(SimpleImputer(strategy="median"), StandardScaler())
X_train = prep.fit_transform(X_train).astype("float32")
X_test = prep.transform(X_test).astype("float32")

model = tf.keras.Sequential([
    tf.keras.Input(shape=(X_train.shape[1],)),
    tf.keras.layers.Dense(16, activation="relu"),
    tf.keras.layers.Dense(1, activation="sigmoid"),
])
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])
model.fit(X_train, y_train, epochs=3, batch_size=32, verbose=0)
print(model.evaluate(X_test, y_test, return_dict=True, verbose=0))
prob = model.predict(X_test, verbose=0).ravel()
pred = (prob >= 0.5).astype(int)
print(prob.shape, pred[:5])
```

`Input(shape=(열 수,))`에는 전체 행 수를 넣지 않습니다. 회귀에서는 연속값을 출력하도록 마지막 층과 손실 함수를 바꾸고 MAE를 함께 출력합니다.

[TensorFlow Keras Sequential 문서](https://www.tensorflow.org/api_docs/python/tf/keras/Sequential)
