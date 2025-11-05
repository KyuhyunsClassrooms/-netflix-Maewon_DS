# 📊 데이터 시각화 실습 - 학생용 가이드

안녕하세요! 이 리포지토리에서 **실제 데이터를 활용한 분석과 시각화**를 배우게 됩니다. 🎉  
걱정하지 마세요 - 차근차근 따라오면 누구나 멋진 대시보드를 만들 수 있어요!

---

## 🎯 이번 시간에 배울 것

1. **pandas**로 실제 Netflix & Spotify 데이터 분석하기
2. **Streamlit**으로 인터랙티브 대시보드 만들기
3. **Streamlit Cloud**에 내 작품 배포해서 친구들에게 자랑하기!

## 📊 사용하는 데이터

### Netflix 영화/TV쇼 데이터 (8,807개)
- Netflix에서 제공하는 **실제 콘텐츠 정보**
- 제목, 감독, 출연진, 국가, 출시연도, 장르 등
- 데이터로 알 수 있는 것들:
  - 어느 나라 콘텐츠가 가장 많을까?
  - 최근에 어떤 장르가 인기일까?
  - 한국 콘텐츠는 몇 개나 될까?

### Spotify 한국 Top 50 스트리밍 차트 (27,800개)
- 2023년 한국 Spotify **실제 차트 데이터**
- 곡명, 아티스트, 인기도, 재생시간, 발매일 등
- 데이터로 알 수 있는 것들:
  - 어떤 아티스트가 차트를 장악했을까?
  - 인기곡들의 특징은?
  - 시간에 따른 트렌드 변화는?

---

## 🚀 시작하기

### Step 1: 환경 설정 (5분)

#### GitHub Codespaces 사용하는 경우 (추천)
1. 이 리포지토리 페이지에서 **Code** 버튼 클릭
2. **Codespaces** 탭 선택
3. **Create codespace on main** 클릭
4. 잠시 기다리면 브라우저에서 VS Code가 열립니다!

#### 로컬 컴퓨터에서 작업하는 경우
```bash
# 1. 리포지토리 복제
git clone <your-repo-url>
cd streamlit-data-classroom

# 2. 필요한 패키지 설치
pip install -r requirements.txt
```

---

## 📚 실습 순서

### 🧹 Part 1: 데이터 전처리 (45분)

1. `notebooks/preprocessing.ipynb` 파일을 엽니다
2. 위에서부터 차례대로 셀을 실행합니다 (Shift + Enter)
3. 각 셀이 무엇을 하는지 주석을 읽으며 이해해보세요

**배우게 될 것들:**
- `pd.read_csv()` - CSV 파일 불러오기
- `.info()`, `.describe()` - 데이터 개요 파악
- `.isna()` - 결측치(빈 값) 찾기
- `.fillna()` - 결측치 채우기
- `.str.contains()` - 문자열 검색
- 새로운 컬럼 만들기:
  - `decade` - 출시 연대 (예: 2020 → 2020년대)
  - `is_korean` - 한국 콘텐츠 여부
  - `title_length` - 제목 길이

**실습할 데이터:**
- Netflix: 8,807개의 실제 영화/TV쇼 데이터
- 12개 컬럼 (제목, 감독, 출연진, 국가, 장르 등)

**결과물:** `data/netflix_cleaned.csv` 파일이 생성됩니다!

---

### 🎨 Part 2: 대시보드 만들기 (60분)

**⚠️ 중요: `app.py` 파일에는 TODO 과제가 있습니다!**

`app.py`를 열면 15개의 TODO 과제가 있습니다. 빈칸을 채우며 대시보드를 완성하세요!

#### 📝 TODO 과제 목록 (총 15개)

**기본 설정 (쉬움 ⭐)**
- TODO 1: 제목 입력하기
- TODO 2: 데이터셋 옵션 추가하기  
- TODO 3: 데이터 파일 경로 입력하기

**데이터 표시 (쉬움 ⭐)**
- TODO 4: 데이터프레임 표시하기
- TODO 5: 메트릭 만들기 (설명용)

**산점도 (보통 ⭐⭐)**
- TODO 6: Y축 선택 박스 만들기
- TODO 7: 산점도 x, y 값 입력하기

**막대그래프 (보통 ⭐⭐)**
- TODO 8: value_counts() 메서드 사용하기
- TODO 9: 막대그래프 데이터 입력하기

**히스토그램 (보통 ⭐⭐)**
- TODO 10: 히스토그램 x 값 입력하기
- TODO 11: median() 메서드 추가하기

**히트맵 (보통 ⭐⭐)**
- TODO 12: corr() 메서드 추가하기
- TODO 13: 히트맵 그리기 (설명용)

**인사이트 (쉬움 ⭐)**
- TODO 14: 텍스트 입력 영역 (설명용)
- TODO 15: 파일 저장 기능 (도전 과제 ⭐⭐⭐)

**파생변수 분석 (보너스! ⭐⭐⭐)**
- TODO 16: 제목 길이 히스토그램 만들기
- TODO 17: 콘텐츠 나이 분포 그리기
- TODO 18: 최근 콘텐츠 비율 파이차트 만들기

💡 **자세한 설명은 `TODO_LIST.md` 파일을 참고하세요!**

#### 실습 방법
1. 터미널을 엽니다
2. 다음 명령어를 입력합니다:
   ```bash
   streamlit run app.py
   ```
3. TODO를 하나씩 완성하며 저장하고 새로고침해보세요!
4. 막히면 `app_complete.py`를 참고하세요 (완성 코드)

**대시보드 사용법:**
- 왼쪽 사이드바에서 데이터셋을 선택할 수 있어요:
  - **Netflix 정제 데이터**: 전처리한 Netflix 데이터
  - **Spotify 한국 차트**: 27,800개의 실제 차트 데이터
  - **파일 업로드**: 본인만의 CSV 파일 분석
  
- 5가지 탭에서 다양한 그래프를 볼 수 있어요:
  - 📊 **산점도 (Scatter Plot)**: 두 변수 간의 관계 (예: 인기도 vs 재생시간)
  - 📊 **막대그래프 (Bar Chart)**: 카테고리별 분포 (예: 아티스트별 곡 수)
  - 📊 **히스토그램 (Histogram)**: 숫자 데이터의 분포 (예: 재생시간 분포)
  - 🔥 **상관관계 히트맵 (Correlation Heatmap)**: 변수 간 상관관계
  - 🔬 **파생변수 분석 (보너스!)**: 제목 길이, 콘텐츠 나이 등 심화 분석

- 맨 아래에서 인사이트를 작성해보세요!

**도전 과제:**
- `app.py` 파일을 열어서 코드를 살펴보세요
- 제목이나 색상을 바꿔보세요
- 새로운 그래프를 추가해볼까요?
- Spotify 데이터로 아티스트별 분석을 해보세요!
- 🔬 파생변수 탭에서 TODO 16-18을 완성해보세요!

---

### 🚀 Part 3: 세상에 공개하기 - Streamlit Cloud 배포 (30분)

이제 여러분의 대시보드를 전 세계에 공개할 시간입니다!

#### 1단계: GitHub에 코드 올리기
```bash
git add .
git commit -m "나의 첫 데이터 대시보드 완성!"
git push
```

#### 2단계: Streamlit Cloud 배포
1. [https://streamlit.io/cloud](https://streamlit.io/cloud) 접속
2. GitHub 계정으로 로그인
3. **New app** 버튼 클릭
4. 다음 정보 입력:
   - **Repository**: 여러분의 리포지토리 선택
   - **Branch**: `main`
   - **Main file path**: `app.py`
5. **Deploy!** 버튼 클릭
6. 2-3분 기다리면 여러분만의 URL이 생성됩니다!
   - 예시: `https://your-app-name.streamlit.app`

---

## 📤 제출하기

완성했나요? 축하합니다! 🎉 이제 제출할 차례입니다.

**제출해야 할 것들:**
1. ✅ 정제된 데이터 파일 (`data/netflix_cleaned.csv`)
2. ✅ Streamlit 앱 URL (`https://....streamlit.app`)
3. ✅ 그래프 스크린샷 2장
   - Netflix 데이터 분석 결과 1장
   - Spotify 차트 분석 결과 1장
4. ✅ 인사이트 3개 이상 작성
   - 예시 1: "Netflix에서 2020년대 한국 콘텐츠가 급증했다"
   - 예시 2: "Spotify 차트에서 Jimin의 'Like Crazy'가 1위를 차지"
   - 예시 3: "인기곡들은 대부분 3-4분 길이"

---

## 🆘 도움말

### 자주 묻는 질문

**Q: 셀을 실행했는데 에러가 나요!**  
A: 에러 메시지를 잘 읽어보세요. 대부분 다음 중 하나입니다:
- 파일 경로가 잘못됨 → 경로를 확인하세요 (`../data/netflix_titles.csv`)
- 패키지가 설치되지 않음 → `pip install -r requirements.txt` 다시 실행
- 이전 셀을 실행하지 않음 → 위에서부터 차례대로 실행하세요

**Q: Streamlit 앱이 실행되지 않아요!**  
A: 터미널에서 다음을 확인하세요:
```bash
# 현재 디렉토리 확인
pwd  # Windows에서는 cd

# Maewon_DS 폴더에 있어야 합니다
# 아니라면 이동하세요
cd Maewon_DS

# 다시 실행
streamlit run app.py
```

**Q: Spotify 데이터가 너무 많아서 느려요!**  
A: 정상입니다! 27,800개 데이터라 로딩에 시간이 걸릴 수 있어요. 
   - 상위 1,000개만 보려면: `df.head(1000)` 사용
   - 특정 기간만 필터링: `df[df['date'] >= '2023-05-01']`

**Q: Netflix 데이터에 한글이 깨져요!**  
A: CSV 파일 인코딩 문제입니다:
```python
df = pd.read_csv('../data/netflix_titles.csv', encoding='utf-8')
```

**Q: 배포가 안 돼요!**  
A: Streamlit Cloud에서 에러 로그를 확인하세요. 주로:
- GitHub에 코드를 push하지 않음 → `git push` 실행
- `requirements.txt`에 패키지가 빠짐 → 필요한 패키지 추가
- `app.py` 파일 경로가 잘못됨 → Main file path를 `app.py`로 정확히 입력

**Q: 더 멋지게 만들고 싶어요!**  
A: 대단해요! 이런 걸 시도해보세요:
- [Streamlit 공식 문서](https://docs.streamlit.io) 참고
- `st.columns()`, `st.expander()` 같은 레이아웃 기능
- Plotly Express의 다양한 그래프 옵션
- 시계열 분석 (Spotify 날짜 데이터 활용)
- 아티스트별 상세 페이지 만들기

---

## 📁 파일 구조

```
Maewon_DS/
├─ app.py                          # 🎓 학생 실습용 파일 (TODO 빈칸 포함)
├─ app_complete.py                 # ✅ 완성 코드 (참고용)
├─ requirements.txt                # 필요한 패키지 목록
├─ README.md                       # 이 파일! (학생용 가이드)
├─ slide_prompt.md                 # 수업 슬라이드 프롬프트
├─ .gitignore                      # Git에서 무시할 파일들
├─ data/
│  ├─ netflix_titles.csv           # Netflix 실제 데이터 (8,807개)
│  ├─ spotify-streaming-top-50-south-korea.csv  # Spotify 한국 차트 (27,800개)
│  └─ netflix_cleaned.csv          # (실습 후 생성) 정제된 Netflix 데이터
└─ notebooks/
   └─ preprocessing.ipynb          # 데이터 전처리 실습 노트북
```

### 💡 파일 사용 가이드

**`app.py` (학생 실습용)**
- TODO 빈칸이 있는 학습용 파일
- 총 15개의 TODO 과제
- 주석과 힌트가 포함되어 있습니다
- 이 파일을 완성하는 것이 목표!

**`app_complete.py` (참고용)**
- 완성된 코드
- 막힐 때 참고하세요
- 정답 확인용

**실습 방법:**
1. `app.py`를 열어서 TODO를 찾습니다
2. 주석과 힌트를 읽고 빈칸을 채웁니다
3. 저장 후 `streamlit run app.py`로 실행해봅니다
4. 막히면 `app_complete.py`를 참고하세요!

---

## 💡 추가 학습 자료

### 공식 문서
- [pandas 공식 튜토리얼](https://pandas.pydata.org/docs/getting_started/intro_tutorials/)
- [Streamlit 공식 문서](https://docs.streamlit.io)
- [Plotly 그래프 갤러리](https://plotly.com/python/)

### 추가 데이터셋 추천
- [Kaggle 무료 데이터셋](https://www.kaggle.com/datasets)
- [공공데이터포털](https://www.data.go.kr/)
- [서울 열린데이터광장](https://data.seoul.go.kr/)

### 발전 아이디어
1. **시계열 분석**: Spotify 날짜별 차트 변화 분석
2. **네트워크 그래프**: Netflix 출연진 관계도
3. **감정 분석**: 곡 제목이나 가사 분석
4. **예측 모델**: 인기도 예측 머신러닝 모델
5. **실시간 데이터**: Spotify API 연동

---

**화이팅! 여러분은 할 수 있어요!** 🚀✨

궁금한 점이 있으면 언제든지 선생님께 질문하세요!
