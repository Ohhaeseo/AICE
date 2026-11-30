# 06. Keras 딥러닝 · 실습

[전체 목차](../README.md) · [개념 보기](concept.md) · [이전 챕터](../05-machine-learning/practice.md) · [다음 챕터](../07-mock-exam/practice.md)

## 시작 코드

```python
import pandas as pd
import tensorflow as tf
from sklearn.impute import SimpleImputer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

tf.keras.utils.set_random_seed(42)
df = pd.read_csv("study/data/customers.csv").drop_duplicates("customer_id")
features = ["tenure", "monthly_fee", "usage_gb", "tickets", "autopay"]
```

## 문제

1. `next_bill`을 타깃으로 사용해 25% 평가 세트를 분리하세요. 시드는 42로 설정합니다. 입력에는 중앙값 대치와 스케일링을 하고 결과를 `float32`로 변환하세요.
2. 은닉층 16개 유닛과 ReLU를 사용한 회귀 모델 `reg_net`을 만드세요. 마지막 층은 유닛 하나, 손실은 MSE, 평가 지표는 MAE로 지정하세요.
3. 5 epoch 학습 후 `evaluate(return_dict=True)`로 계산한 지표를 `reg_metrics`에, 1차원 예측 배열을 `reg_pred`에 저장하세요.
4. 이진 분류에서 같은 구조를 쓴다면 바꿔야 할 출력층, 손실 함수, 예측 후처리를 설명하세요.

## 확인 기준

- 모델 입력은 5열, 예측 개수는 60개입니다.
- `reg_metrics`에서 손실과 MAE를 확인할 수 있습니다.
- 새 커널에서 처음부터 실행해도 학습과 평가가 끝납니다. 초기 5 epoch 수치는 환경에 따라 달라질 수 있습니다.
