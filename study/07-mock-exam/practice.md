# 07. 90분 종합 모의고사 · 실습

[전체 목차](../README.md) · [개념 보기](concept.md) · [이전 챕터](../06-keras/practice.md)

## 진행 방식

새 노트북과 90분 타이머를 준비하세요. 아래 경로의 **모의고사용 새 CSV**를 사용합니다. 셀 번호를 붙이고 각 문항의 결과를 요구한 변수에 저장하세요. 표의 배점 합계는 100점입니다.

| 문항 | 배점 | 요구사항 |
| --- | ---: | --- |
| 1 | 5 | `study/data/mock_customers.csv`를 `raw`에 읽고 (행, 열) 튜플을 `raw_shape`에 저장합니다. |
| 2 | 5 | 열별 결측치 개수를 Series `missing_counts`에 저장합니다. |
| 3 | 6 | 가입 기간 18개월 이상이고 North 지역인 행에서 ID와 가입 기간을 골라 가입 기간 내림차순의 `north_long`을 만듭니다. |
| 4 | 7 | 요금제별 고객 행 수 `rows`와 평균 월 요금 `mean_fee`를 포함한 DataFrame `plan_report`를 만듭니다. |
| 5 | 5 | 지역별 `usage_gb`의 박스플롯을 만들고 반환된 Axes를 `usage_plot`에 저장합니다. |
| 6 | 6 | ID별 첫 행만 남겨 `clean`에 저장합니다. |
| 7 | 6 | `clean`에 `fee_per_month`를 추가합니다. 값은 `monthly_fee / tenure`이며 기존 월 요금이 비어 있으면 결과도 결측입니다. |
| 8 | 5 | `tenure`, `monthly_fee`, `usage_gb`, `tickets`, `autopay`, `plan`을 이 순서로 `X`에 저장하고, 이탈 여부를 Series `y`에 저장합니다. |
| 9 | 8 | 평가 비율 25%, `random_state=42`, 계층 분할로 `X_train`, `X_test`, `y_train`, `y_test`를 만듭니다. |
| 10 | 10 | 앞의 수치형 5열에 중앙값 대치와 표준화를 적용하고, `plan`은 알 수 없는 범주를 무시하는 원-핫 인코딩을 적용하는 `prep`을 만듭니다. |
| 11 | 9 | `prep`을 학습 세트에 맞추고 변환한 `X_train_ready`와 평가 데이터의 `X_test_ready`를 만듭니다. 두 결과는 밀집 배열로 반환합니다. |
| 12 | 8 | `LogisticRegression(max_iter=500)`을 학습해 `clf`에 저장하고 평가 세트의 범주 예측을 `class_pred`에 저장합니다. |
| 13 | 8 | 혼동행렬을 `cm`, 정확도를 `acc`, 양성 라벨 1의 F1을 `f1`에 저장합니다. |
| 14 | 12 | 변환된 입력으로 은닉층 16유닛 ReLU, 출력층 1유닛 sigmoid인 Keras 모델 `net`을 학습합니다. Adam과 binary cross entropy, 3 epoch, 배치 크기 32를 사용합니다. 확률을 1차원 `net_prob`에 저장합니다. |

## 종료 후 확인

- `raw_shape`는 (324, 10), 중복 제거 후 `clean`은 320행입니다.
- 학습 240행, 평가 80행입니다. 전처리 후 두 배열은 8열입니다.
- `cm`은 2×2이고 합이 80입니다. `class_pred`와 `net_prob`는 각각 80개이며 확률은 0~1입니다.
- 재시작 후 위에서부터 다시 실행해 저장된 변수와 조건을 확인하세요. 점수, 미완료 항목, 한 가지 우선 복습 주제를 기록합니다.

## 문항 리뷰 예시

| 문항 | 막힌 이유 | 재풀이에서 확인할 것 |
| --- | --- | --- |
| 6 | 중복 제거를 전체 행 기준으로 수행 | 남긴 `customer_id`가 모두 고유한지 확인 |
| 11 | 평가 세트에 전처리를 다시 학습 | 학습에는 `fit_transform`, 평가에는 `transform`을 사용했는지 확인 |
