# 02. 조건 조회·집계·결합 · 개념

[전체 목차](../README.md) · [실습 보기](practice.md) · [이전 챕터](../01-python-pandas/concept.md) · [다음 챕터](../03-eda-visualization/concept.md)

## 1. 표, 행, 열, 인덱스

CSV는 쉼표로 값을 나눠 적은 텍스트 형식이에요. `import pandas as pd`로 Pandas를 `pd`라는 이름으로 불러오고, `pd.read_csv("파일.csv")`로 읽으면 행과 열이 있는 **DataFrame**을 얻습니다. `df`는 이 표를 담을 때 자주 쓰는 변수 이름이에요. 표가 여러 개면 `orders`, `stores`처럼 의미가 드러나는 이름도 쓸 수 있어요.

아래 예시는 직접 만든 주문 표로 진행해요. CSV 파일 없이 첫 셀부터 실행할 수 있습니다.

```python
import pandas as pd

orders = pd.DataFrame(
    {
        "store": ["북점", "남점", "북점", "북점"],
        "item": ["노트", "펜", "연필", "자"],
        "price": [30, 20, None, 50],
    },
    index=[101, 102, 103, 104],
)
print(orders)
```

| 용어 | 예시 | 뜻 |
| --- | --- | --- |
| 행 | 노트 주문 | 같은 대상을 설명하는 한 줄 |
| 열 | `price` | 같은 종류의 값이 세로로 모인 항목 |
| 인덱스 | `101` | 행에 붙은 이름표. Pandas가 기본으로 붙일 때는 보통 0부터 시작해요. |
| 위치 | `0` | 맨 위부터 센 순서. 인덱스가 101이어도 첫 행의 위치는 0이에요. |
| Series | `orders["item"]` | 열 하나의 값과 행 인덱스 |
| DataFrame | `orders[["item"]]` | 열 하나라도 표 모양을 유지해요. 안쪽 대괄호는 열 이름 목록이에요. |

`None`으로 비워 둔 수치형 값은 표에서 `NaN`으로 보여요. 값이 비어 있는 행을 찾을 때는 `isna()`를 사용합니다.

## 2. 조건으로 고르기 · 비교, 논리 연산, loc와 iloc

`store_is_north = orders["store"] == "북점"`을 읽어 볼게요. 오른쪽의 `==`는 각 행의 값이 `"북점"`과 **같은지 비교**합니다. 왼쪽의 `=`는 그렇게 얻은 결과를 `store_is_north`에 **저장**합니다.

| 표현 | 뜻 |
| --- | --- |
| `==` / `!=` | 같다 / 다르다 |
| `>=` / `>` | 이상 / 초과 |
| `<=` / `<` | 이하 / 미만 |
| `&` / `\|` / `~` | 두 조건 모두 / 둘 중 하나 이상 / 조건 뒤집기 |

열 한 개를 비교하면 행마다 `True` 또는 `False`가 나와요. 이 참·거짓 목록을 **불리언 마스크**라고 해요. Pandas는 `True`인 행을 남깁니다. 표 전체를 대상으로 두 조건을 묶을 때는 `(조건1) & (조건2)`처럼 **각 비교식을 괄호로 감싸요**.

```python
store_is_north = orders["store"] == "북점"
price_is_known = orders["price"].notna()

print(store_is_north.tolist())  # [True, False, True, True]
print(price_is_known.tolist())  # [True, True, False, True]

print(orders.loc[store_is_north & price_is_known, ["item", "price"]])
print(orders.loc[101, "item"])  # 인덱스 이름표가 101인 행의 item
print(orders.iloc[:2, :2])     # 처음 두 행, 처음 두 열
```

- `loc[행, 열]`은 **행 이름표나 조건**, **열 이름**으로 고릅니다. 열을 여러 개 고를 때는 `["item", "price"]`처럼 목록으로 적습니다.
- `iloc[행, 열]`은 **위치**를 사용합니다. `:2`는 위치 0부터 2 직전까지라는 뜻이에요.
- `notna()`는 값이 있는 곳을 `True`로 표시합니다. 두 예시 조건을 모두 적용하면 노트와 자가 남아요.

### 정렬과 처음 몇 행 확인하기

`sort_values("price")`는 가격을 작은 값부터 정렬해요. `ascending=False`를 넣으면 큰 값부터 정렬합니다. `head(2)`는 그 시점의 표에서 처음 두 행만, `tail(2)`는 마지막 두 행만 가져와요. 가장 큰 두 값을 보고 싶으면 먼저 정렬하고 나서 `head(2)`를 호출해야 합니다.

```python
ranked = orders.sort_values("price", ascending=False)
print(ranked.head(2))  # 자 50, 노트 30
```

## 3. 묶어서 계산하기 · groupby, size, count, mean, agg

`groupby`는 기준 열의 값이 같은 행끼리 묶어요. 위 주문 표에서 `orders.groupby("store")`를 쓰면 북점 주문 세 건과 남점 주문 한 건이 각각 묶입니다. **무엇을 계산할지**는 그다음에 정해요.

| 기능 | 북점 가격이 `30, NaN, 50`이라면 | 결과 |
| --- | --- | ---: |
| `size` | 빈 가격 행도 포함해 몇 행인지 셉니다. | 3 |
| `count` | 선택한 열에 값이 기록된 행만 셉니다. | 2 |
| `mean` | 값이 있는 행들의 평균을 구합니다. `(30 + 50) / 2`입니다. | 40 |

```python
grouped = orders.groupby("store")
print(grouped.size())
print(grouped["price"].count())
print(grouped["price"].mean())
```

`agg`는 **한 묶음에 여러 계산을 적용해 한 표에 정리하는 기능**이에요. 아래의 한 항목을 읽는 순서는 **결과 열 이름 → 원본 열 이름 → 계산 방법**입니다.

```python
store_summary = orders.groupby("store", as_index=False).agg(
    total_orders=("price", "size"),
    average_price=("price", "mean"),
)
print(store_summary)
```

`total_orders=("price", "size")`는 `price`를 사용해 행 수를 세고, 그 결과를 `total_orders`라고 부르라는 뜻이에요. `"size"`도 `"mean"`도 Pandas에 넘기는 계산 이름이에요. `as_index=False`를 쓰면 묶음 이름인 `store`가 결과의 일반 열로 남습니다.

시험 지문에 ‘전체 행 수’가 있으면 `size`, ‘값이 기록된 행 수’가 있으면 `count`를 생각하세요. SQL에서는 각각 `COUNT(*)`와 `COUNT(열)`에 해당합니다. [Pandas 그룹 집계 안내](https://pandas.pydata.org/docs/user_guide/groupby.html)

## 4. 키로 표 연결하기 · merge

**키**는 두 표에서 서로 같은 대상을 찾을 때 비교하는 열이에요. 주문 표와 매장 정보 표 모두에 `store`가 있다면, 주문마다 해당 매장의 주소나 담당 부서를 찾아 옆에 붙일 수 있어요. SQL의 JOIN과 같은 아이디어입니다.

```python
stores = pd.DataFrame({"store": ["북점"], "floor": [2]})
with_floor = orders.merge(stores, on="store", how="left", validate="many_to_one")
print(with_floor[["store", "item", "floor"]])
```

| 부분 | 뜻 |
| --- | --- |
| `orders.merge(stores, ...)` | `orders`가 왼쪽 표, `stores`가 오른쪽 표입니다. |
| `on="store"` | 양쪽에서 `store` 값이 같은 행을 찾습니다. |
| `how="left"` | 왼쪽 주문을 모두 유지합니다. 정보가 없는 남점 주문도 남고 `floor`만 비어요. |
| `how="inner"` | 양쪽에서 짝을 찾은 주문만 남깁니다. 위 예시에서는 북점 주문만 남아요. |
| `validate="many_to_one"` | 왼쪽에는 같은 매장이 여러 번 나올 수 있고, 오른쪽에서는 매장별 정보가 많아야 한 행이어야 합니다. |

오른쪽 표에 북점 정보가 두 줄 있으면 북점 주문 한 건이 두 건으로 늘어날 수 있어요. `validate`는 그런 중복을 오류로 알려줘요. 결합 뒤에는 `len(결과)`로 행 수를, 새 열의 `isna().sum()`으로 찾아오지 못한 정보가 몇 개인지 확인할 수 있습니다. [Pandas 표 결합 안내](https://pandas.pydata.org/docs/user_guide/merging.html)

## 5. 이어 붙이기 · concat과 새 인덱스

`concat`에는 붙일 표를 목록으로 전달합니다. 주문이 날짜별로 두 표에 나뉘어 있으면 첫 표 아래에 둘째 표를 쌓아 한 표로 만들 수 있어요. `axis=0`은 행을 늘리는 방향이고, `axis=1`은 열을 늘리는 방향이에요. 행을 쌓을 때는 같은 이름의 열끼리 맞춰집니다.

```python
monday = pd.DataFrame({"item": ["노트", "펜"]})
tuesday = pd.DataFrame({"item": ["자"]})

print(pd.concat([monday, tuesday], axis=0))
print(pd.concat([monday, tuesday], axis=0, ignore_index=True))
```

첫 결과의 인덱스는 `0, 1, 0`이에요. 각 표가 원래 갖고 있던 이름표를 가져오기 때문이에요. 두 번째 결과는 `ignore_index=True` 덕분에 `0, 1, 2`로 새로 매겨져요. `item` 열 안의 값은 그대로예요. [Pandas concat 안내](https://pandas.pydata.org/docs/reference/api/pandas.concat.html)

## 시험 지시문을 함수로 바꾸기

| 지시문에서 찾을 표현 | 떠올릴 도구 | 제출 전 확인 |
| --- | --- | --- |
| 조건을 만족하는 행에서 지정 열만 고른다 | 조건식과 `loc` | 범위 경계와 열 순서 |
| 큰 값부터 또는 작은 값부터 정렬한다 | `sort_values` | `ascending` 방향 |
| 그룹마다 여러 값으로 요약한다 | `groupby`와 `agg` | 결측 포함 여부와 결과 열 이름 |
| 공통 키로 정보를 붙이고 기준 표의 행을 유지한다 | `merge`와 `how="left"` | 조인 키, 행 수, 누락된 매칭 |
| 여러 부분을 순서대로 쌓고 행 번호를 다시 매긴다 | `concat`과 `ignore_index=True` | 행 순서와 새 인덱스 |
