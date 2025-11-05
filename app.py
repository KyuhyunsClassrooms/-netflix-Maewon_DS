import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ============================================
# 🎓 학생 실습용 파일
# 완성 코드는 app_complete.py 참고!
# ============================================

st.set_page_config(page_title="데이터 시각화 대시보드", page_icon="📊", layout="wide")

# TODO 1: 제목과 설명을 추가하세요
# 힌트: st.title(), st.markdown() 사용
st.title("___________________")  # 제목을 입력하세요
st.markdown("**실제 Netflix & Spotify 데이터로 배우는 데이터 분석**")

with st.sidebar:
    st.header("⚙️ 설정")
    
    # TODO 2: 데이터셋 선택 박스를 만드세요
    # 힌트: st.selectbox() 사용
    dataset_option = st.selectbox(
        "데이터셋 선택",
        ["Netflix 정제 데이터", "_______________", "파일 업로드"]  # Spotify 한국 차트를 추가하세요
    )
    
    st.divider()
    
    if dataset_option == "파일 업로드":
        uploaded_file = st.file_uploader("CSV 파일을 업로드하세요", type=['csv'])
        if uploaded_file is not None:
            df = pd.read_csv(uploaded_file)
            st.success("파일 업로드 완료!")
        else:
            df = None
            st.info("👆 CSV 파일을 업로드하세요")
    elif dataset_option == "Netflix 정제 데이터":
        # TODO 3: Netflix 데이터를 로드하세요
        # 힌트: pd.read_csv() 사용
        df = pd.read_csv("___________________")  # 파일 경로를 입력하세요
        st.success("✅ Netflix 데이터 로드 완료")
        st.info("📦 8,807개의 영화/TV쇼")
    else:  # Spotify 한국 차트
        df = pd.read_csv("data/spotify-streaming-top-50-south-korea.csv")
        st.success("✅ Spotify 데이터 로드 완료")
        st.info("🎵 27,800개의 차트 기록\n📅 2023년 한국 Top 50")

if df is not None:
    st.subheader("🔍 데이터 미리보기")
    # TODO 4: 데이터프레임을 화면에 표시하세요 (처음 10개 행)
    # 힌트: st.dataframe() 사용
    st.dataframe(___________, use_container_width=True)  # df.head(10)을 입력하세요
    
    # TODO 5: 4개의 컬럼으로 메트릭을 표시하세요
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("📊 전체 행 수", f"{len(df):,}")
    with col2:
        st.metric("📋 전체 열 수", len(df.columns))
    with col3:
        missing = df.isna().sum().sum()
        st.metric("🔍 결측치", f"{missing:,}")
    with col4:
        numeric_cnt = len(df.select_dtypes(include=['number']).columns)
        st.metric("🔢 숫자형 컬럼", numeric_cnt)
    
    st.divider()
    
    st.subheader("📈 데이터 시각화")
    st.markdown("💡 **Tip**: 각 탭에서 다양한 그래프를 탐색하고, 데이터에서 인사이트를 찾아보세요!")
    
    tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 산점도", "📊 막대그래프", "📊 히스토그램", "🔥 상관관계", "🔬 파생변수"])

    
    with tab1:
        st.markdown("### 📊 산점도 (Scatter Plot)")
        st.caption("두 숫자형 변수 간의 관계를 시각화합니다.")
        
        numeric_cols = df.select_dtypes(include=['number']).columns.tolist()
        
        if len(numeric_cols) >= 2:
            # TODO 6: X축과 Y축을 선택하는 selectbox를 만드세요
            col_x = st.selectbox("X축 선택", numeric_cols, key="scatter_x")
            col_y = st.selectbox("___________", ___________, key="scatter_y", index=1 if len(numeric_cols) > 1 else 0)  # Y축 선택 추가
            
            # 색상 옵션 추가
            color_col = st.selectbox("색상 구분 (선택)", ["없음"] + df.select_dtypes(include=['object']).columns.tolist()[:5], key="scatter_color")
            
            # TODO 7: 산점도를 그리세요
            # 힌트: px.scatter() 사용
            if color_col == "없음":
                fig = px.scatter(df, x=_______, y=_______, 
                               title=f"{col_x} vs {col_y}",
                               opacity=0.6)
            else:
                fig = px.scatter(df, x=col_x, y=col_y, color=color_col,
                               title=f"{col_x} vs {col_y} (색상: {color_col})",
                               opacity=0.6)
            
            st.plotly_chart(fig, use_container_width=True)
            
            # 상관계수 표시
            correlation = df[col_x].corr(df[col_y])
            st.info(f"📊 상관계수: {correlation:.3f}")
        else:
            st.info("숫자형 열이 2개 이상 필요합니다.")
    
    with tab2:
        st.markdown("### 📊 막대그래프 (Bar Chart)")
        st.caption("카테고리별 빈도수를 비교합니다.")
        
        categorical_cols = df.select_dtypes(include=['object']).columns.tolist()
        
        if categorical_cols:
            col_cat = st.selectbox("카테고리 선택", categorical_cols, key="bar_cat")
            top_n = st.slider("상위 몇 개 표시?", 5, 20, 10, key="bar_topn")
            
            # TODO 8: value_counts()로 빈도수를 계산하세요
            # 힌트: df[col_cat].value_counts().head(top_n)
            value_counts = df[col_cat]._______________.head(top_n)  # value_counts() 메서드를 추가하세요
            
            # TODO 9: 막대그래프를 그리세요
            fig = px.bar(x=_______________, y=_______________, 
                        labels={'x': col_cat, 'y': '개수'},
                        title=f"{col_cat} 분포 (상위 {top_n}개)",
                        color=value_counts.values,
                        color_continuous_scale='Viridis')
            st.plotly_chart(fig, use_container_width=True)
            
            # 통계 표시
            st.info(f"📊 총 고유값 수: {df[col_cat].nunique()}개")
        else:
            st.info("카테고리형 열이 없습니다.")
    
    with tab3:
        st.markdown("### 📊 히스토그램 (Histogram)")
        st.caption("숫자형 데이터의 분포를 확인합니다.")
        
        if numeric_cols:
            col_hist = st.selectbox("열 선택", numeric_cols, key="hist_col")
            bins = st.slider("구간 수 (bins)", 10, 100, 30, key="hist_bins")
            
            # TODO 10: 히스토그램을 그리세요
            # 힌트: px.histogram() 사용, marginal="box"로 박스플롯 추가
            fig = px.histogram(df, x=___________, 
                             title=f"{col_hist} 분포", 
                             nbins=bins,
                             marginal="box")
            st.plotly_chart(fig, use_container_width=True)
            
            # TODO 11: 기술통계를 표시하세요
            col1, col2, col3, col4 = st.columns(4)
            with col1:
                st.metric("평균", f"{df[col_hist].mean():.2f}")
            with col2:
                st.metric("중앙값", f"{df[col_hist]._________():.2f}")  # median() 메서드 추가
            with col3:
                st.metric("최소값", f"{df[col_hist].min():.2f}")
            with col4:
                st.metric("최대값", f"{df[col_hist].max():.2f}")
        else:
            st.info("숫자형 열이 없습니다.")
    
    with tab4:
        st.markdown("### 🔥 상관관계 히트맵 (Correlation Heatmap)")
        st.caption("숫자형 변수들 간의 상관관계를 한눈에 확인합니다.")
        
        if len(numeric_cols) >= 2:
            # TODO 12: 상관관계 행렬을 계산하세요
            # 힌트: df[numeric_cols].corr() 사용
            corr_matrix = df[numeric_cols]._________()  # corr() 메서드 추가
            
            # TODO 13: 히트맵을 그리세요
            fig = px.imshow(corr_matrix, 
                          text_auto=".2f",
                          title="상관관계 히트맵 (-1 ~ 1)",
                          color_continuous_scale='RdBu_r',
                          aspect="auto",
                          zmin=-1, zmax=1)
            st.plotly_chart(fig, use_container_width=True)
            
            st.markdown("""
            💡 **히트맵 읽는 법**:
            - 🔴 빨간색에 가까울수록: 강한 음의 상관관계 (하나가 증가하면 다른 하나는 감소)
            - ⚪ 하얀색에 가까울수록: 상관관계 없음
            - 🔵 파란색에 가까울수록: 강한 양의 상관관계 (함께 증가하거나 감소)
            """)
        else:
            st.info("숫자형 열이 2개 이상 필요합니다.")
    
    with tab5:
        st.markdown("### 🔬 파생변수 분석 (보너스!)")
        st.caption("전처리에서 만든 파생변수들을 활용해봅시다.")
        
        # TODO 16 (보너스): 제목 길이 히스토그램을 만드세요
        # 힌트: 'title_length' 컬럼이 있는지 확인하고, px.histogram() 사용
        
        if dataset_option == "Netflix 정제 데이터":
            if 'title_length' in df.columns:
                st.markdown("#### 📏 제목 길이 분석")
                
                # 제목 길이 히스토그램
                fig = px.histogram(df, x='___________',  # title_length를 입력하세요
                                 title='Netflix 제목 길이 분포',
                                 labels={'title_length': '글자 수'},
                                 nbins=30,
                                 color_discrete_sequence=['#E50914'])
                st.plotly_chart(fig, use_container_width=True)
                
                avg_length = df['title_length'].mean()
                st.info(f"💡 평균 제목 길이: {avg_length:.1f}자")
            
            # TODO 17 (보너스): 콘텐츠 나이별 분포를 그려보세요
            if 'content_age' in df.columns:
                st.markdown("#### ⏰ 콘텐츠 나이 분석")
                
                fig = px.histogram(df, x='___________',  # content_age를 입력하세요
                                 title='콘텐츠 나이 분포',
                                 labels={'content_age': '나이 (년)'},
                                 nbins=40,
                                 color_discrete_sequence=['#E50914'])
                st.plotly_chart(fig, use_container_width=True)
                
                recent_5years = (df['content_age'] <= 5).sum()
                recent_pct = (recent_5years / len(df)) * 100
                st.info(f"💡 최근 5년 콘텐츠: {recent_pct:.1f}%")
            
            # TODO 18 (보너스): 최근 콘텐츠 비율을 파이 차트로 그려보세요
            if 'is_recent' in df.columns:
                st.markdown("#### 🆕 최근 vs 오래된 콘텐츠")
                
                recent_counts = df['is_recent'].value_counts()
                
                fig = px.pie(values=___________,  # recent_counts.values를 입력하세요
                           names=['오래된 콘텐츠', '최근 콘텐츠'],
                           title='최근 5년 콘텐츠 비율',
                           color_discrete_sequence=['#564d4d', '#E50914'],
                           hole=0.4)
                st.plotly_chart(fig, use_container_width=True)
            
            st.divider()
            st.success("🎉 파생변수 분석 완료! 데이터에서 더 많은 인사이트를 발견하셨나요?")
            
        else:
            st.info("🎬 파생변수 분석은 Netflix 데이터에서만 가능합니다!")
    
    st.divider()
    
    st.subheader("💡 인사이트 작성하기")
    st.markdown("그래프를 분석하고 발견한 인사이트를 작성해보세요!")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # TODO 14: 텍스트 입력 영역을 만드세요
        # 힌트: st.text_area() 사용
        insight = st.text_area(
            "📝 인사이트 입력",
            placeholder="예시:\n- Netflix에서 2020년 이후 한국 콘텐츠가 급증했다\n- Spotify 차트에서 Jimin의 곡이 장기간 1위를 유지했다\n- 인기곡들은 대부분 3~4분 길이에 집중되어 있다",
            height=150
        )
        
        if insight:
            st.success(f"✅ 인사이트 작성 완료!")
            st.balloons()
            
            # TODO 15: [도전 과제] 인사이트를 파일로 저장하는 기능을 만들어보세요
            # 힌트: open()으로 파일 열기, write()로 저장
            if st.button("📥 텍스트 파일로 저장"):
                with open("insights.txt", "a", encoding="utf-8") as f:
                    f.write(f"\n=== {dataset_option} 분석 ===\n")
                    f.write(f"{insight}\n")
                st.success("insights.txt 파일에 저장되었습니다!")
    
    with col2:
        st.markdown("### 💡 좋은 인사이트란?")
        st.markdown("""
        1. **구체적**: "많다" → "2020년 대비 2배 증가"
        2. **데이터 기반**: 그래프에서 확인 가능
        3. **의미있음**: "왜 중요한가?" 생각하기
        4. **실행가능**: 다음 행동 제안
        """)

else:
    st.info("👈 사이드바에서 데이터셋을 선택하거나 파일을 업로드하세요.")
    
    st.markdown("---")
    st.markdown("### 🚀 시작하기")
    st.markdown("""
    #### 1️⃣ Netflix 데이터 분석
    - `notebooks/preprocessing.ipynb` 실행
    - 전처리된 데이터로 영화/TV쇼 트렌드 분석
    
    #### 2️⃣ Spotify 차트 분석
    - 한국 Top 50 차트 데이터 탐색
    - 아티스트별, 시간별 인기도 분석
    
    #### 3️⃣ 나만의 데이터
    - CSV 파일 업로드
    - 자유롭게 시각화 실습
    """)

st.divider()
st.caption("Made with ❤️ for 데이터 시각화 실습 | Streamlit + Plotly")

# 페이지 하단에 데이터 정보 표시
with st.expander("ℹ️ 데이터셋 정보"):
    st.markdown("""
    ### 📊 Netflix 데이터
    - **출처**: Netflix 공식 데이터
    - **규모**: 8,807개 영화/TV쇼
    - **컬럼**: show_id, type, title, director, cast, country, date_added, release_year, rating, duration, listed_in, description
    
    ### 🎵 Spotify 데이터
    - **출처**: Spotify Top 50 - South Korea
    - **규모**: 27,800개 차트 기록
    - **기간**: 2023년
    - **컬럼**: date, position, song, artist, popularity, duration_ms, album_type, total_tracks, release_date, is_explicit, album_cover_url
    """)
