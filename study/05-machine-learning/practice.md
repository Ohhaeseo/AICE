# 05. 머신러닝 분류·회귀 · 실습

[전체 목차](../README.md) · [개념 보기](concept.md) · [이전 챕터](../04-preprocessing/practice.md) · [다음 챕터](../06-keras/practice.md)

## 시작 코드

```python
import pandas as pd

df = pd.read_csv("study/data/customers.csv").drop_duplicates("customer_id")
features = ["tenure", "monthly_fee", "usage_gb", "tickets", "autopay"]
```

## 문제

1. `features`로 `churn`을 예측하세요. 평가 비율 25%, `random_state=42`, 타깃 기준 계층 분할을 적용합니다.
2. 중앙값 대치 → 스케일링 → 로지스틱 회귀 파이프라인을 만든 후 `class_pred`와 2×2 혼동행렬 `class_confusion`을 저장하세요. 양성 라벨 1의 Precision, Recall, F1도 계산하세요.
3. 같은 입력으로 `next_bill`을 예측하세요. 평가 비율과 시드는 유지하고 선형회귀를 사용합니다. 예측을 `bill_pred`, MAE와 RMSE를 각각 `bill_mae`, `bill_rmse`에 저장하세요.
4. 가장 잦은 클래스를 예측하는 분류기와 평균을 예측하는 회귀기를 기준선으로 만들어 비교하세요. 분류에서는 정확도와 F1을 함께 기록하세요.

## 확인 기준

- 두 모델의 예측 개수는 각각 60개이며 혼동행렬의 합은 60입니다.
- MAE와 RMSE는 유한한 수이며 RMSE는 MAE 이상입니다.
- `customer_id`, `churn`, `next_bill`이 입력 목록에 섞이지 않습니다.
