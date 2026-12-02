# AICE Associate 학습 자료

Python으로 CSV를 읽는 첫 실습부터 90분 종합 모의고사까지 이어지는 교재입니다. 각 챕터에서 **개념 → 코드 예제 → 직접 풀이 → 결과 확인** 순서로 진행하세요.

## 챕터 목차

| 챕터 | 개념 | 실습 | 챕터 권장 시간 |
| --- | --- | --- | --- |
| 01. Python·NumPy와 CSV | [개념](01-python-pandas/concept.md) | [실습](01-python-pandas/practice.md) | 45–75분 |
| 02. 조건 조회·집계·결합 | [개념](02-query-aggregate-join/concept.md) | [실습](02-query-aggregate-join/practice.md) | 60–90분 |
| 03. 탐색·통계·시각화 | [개념](03-eda-visualization/concept.md) | [실습](03-eda-visualization/practice.md) | 60–90분 |
| 04. 전처리와 데이터 누수 | [개념](04-preprocessing/concept.md) | [실습](04-preprocessing/practice.md) | 75–100분 |
| 05. 머신러닝 분류·회귀 | [개념](05-machine-learning/concept.md) | [실습](05-machine-learning/practice.md) | 90–120분 |
| 06. Keras 딥러닝 | [개념](06-keras/concept.md) | [실습](06-keras/practice.md) | 90–120분 |
| 07. 90분 종합 모의고사 | [개념](07-mock-exam/concept.md) | [실습](07-mock-exam/practice.md) | 90분 + 오답 45분 |

권장 시간은 이 교재를 한 번 진행하는 기준입니다. 시험까지 남은 학습 시간은 반복 풀이와 오답 보완에 쓰세요.

[1일차 노트북](../AICE_DAY01.ipynb) · [2일차 노트북](../AICE_DAY02.ipynb) · [3일차 노트북](../AICE_DAY03.ipynb) · [4일차 노트북](../AICE_DAY04.ipynb)

[1~4일차 암기노트](review-01-04.md)

## JupyterLab에서 시작하기

1. AICE 폴더의 `Start-AICE-JupyterLab.cmd`를 더블클릭합니다.
2. JupyterLab 파일 브라우저의 최상위(AICE 폴더)에 Python 3 노트북을 만듭니다. 실습 파일 경로는 이 위치를 기준으로 합니다.
3. 개념 코드가 실행되면 **실습은 새 노트북에서 시작 코드부터** 실행합니다. 직접 풀이 후 확인 기준을 비교합니다.
4. 모의고사는 새 커널과 전용 CSV로 진행합니다. 풀이를 끝낸 뒤 커널 재시작 후 위에서부터 다시 실행합니다.

## 연습용 데이터

이 교재의 CSV는 연습을 위해 생성한 가상 고객 데이터입니다.

| 파일 | 용도 |
| --- | --- |
| [customers.csv](data/customers.csv) | 챕터 1~6. 중복 4행을 포함한 244행 |
| [plans.csv](data/plans.csv) | 요금제 이름과 지원 등급을 연결하는 3행 |
| [mock_customers.csv](data/mock_customers.csv) | 챕터 7. 별도 고객으로 생성한 324행 |

| 열 | 의미 |
| --- | --- |
| `customer_id`, `region`, `plan` | 고객 ID, 지역, 요금제 |
| `tenure`, `monthly_fee`, `usage_gb` | 가입 기간(개월), 월 요금, 사용량(GB) |
| `tickets`, `autopay` | 문의 건수, 자동 결제 여부(0/1) |
| `churn`, `next_bill` | 이탈 여부(0/1), 다음 달 청구액. 예측할 정답 열이며 입력에서는 제외 |

실제 시험의 파일 배치와 제출 절차는 [AICE 공식 사전 환경 안내](https://aice.study/certi/practice/examRoom)에서 확인하세요.
