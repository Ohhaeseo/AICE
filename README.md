# AICE Associate 학습 계획

목표는 2026년 12월 18일 AICE Associate 합격이다. 11월 30일부터 12월 17일까지 평일 3시간씩 총 42시간을 실습한다. 공식 시험 환경이 열리기 전에는 JupyterLab을 사용한다.

| 기간 | 실습 목표 |
| --- | --- |
| 11/30~12/4 | CSV 불러오기, Pandas 탐색·집계, 시각화, 결측치·범주형 데이터 처리. 첫날 30분 진단, 금요일 45분 제한 풀이 |
| 12/7~12/11 | scikit-learn과 Keras로 분류·회귀 실습. 데이터 분할부터 예측·평가까지 직접 실행. 12/11 공식 시험 환경 첫 체험과 전 범위 모의고사 90분 |
| 12/14~12/17 | 12/14 분류 모의 45분, 12/15 취약 영역 모의 45분과 진도 보충, 12/16 전 범위 모의 90분, 12/17 오답 재풀이와 환경 최종 점검 |

모의고사는 힌트 없이 풀고 점수, 미완료 문항, 오류 원인을 기록한다. 두 전 범위 모의고사를 같은 기준으로 비교하며 최종 목표는 90점이다.

## 학습 자료

- [챕터별 개념·실습 목차](study/README.md)
- [HTML 목차](study/index.html)는 저장소를 내려받은 뒤 브라우저에서 엽니다.
- Windows에서 처음 실습 환경을 만들 때는 저장소 폴더에서 아래를 실행한 뒤 [JupyterLab 실행 파일](Start-AICE-JupyterLab.cmd)을 엽니다.

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install jupyterlab numpy pandas matplotlib seaborn scikit-learn tensorflow
```

## 시작 전 준비

- 12월 10일까지 [JupyterLab](https://jupyter.org/install)에서 `.ipynb`와 CSV를 열고, 셀 실행·변수 저장·커널 재시작 후 재실행을 연습한다.
- [AICE](https://aice.study/certi/examSchedule)에서 12월 18일 응시 시간과 접수 완료 여부를 확인한다. 접수 마감은 12월 11일이다.
- 12월 11~17일에는 응시할 PC에서 [공식 시험 환경](https://aice.study/certi/practice/examRoom)을 체험한다. AICE 시험 → 시험 응시 → 사전 환경점검 → 시험 환경으로 들어가 데이터 경로, 셀 실행, 답안 저장·제출 절차를 확인한다. Python·라이브러리 버전과 허용 도구는 해당 회차 안내를 기준으로 맞춘다.
