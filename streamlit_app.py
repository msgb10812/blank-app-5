import streamlit as st
import pandas as pd

# 1. 페이지 설정 및 제목
st.set_page_config(page_title="도서 검색 시스템", page_icon="📚", layout="centered")
st.title("📚 미니 도서 검색 시스템")
st.write("찾으시는 도서 이름을 입력하시면 위치와 대출 가능 여부를 알려드립니다.")

# 2. 도서 데이터 정의 (Pandas 데이터프레임을 쓰면 관리가 훨씬 편해요!)
@st.cache_data # 데이터를 매번 새로 로딩하지 않도록 캐싱
def load_data():
    data = {
        "책 제목": ["해리포터", "어린 왕자", "삼국지"],
        "책 위치": ["A구역", "B구역", "C구역"],
        "대출 상태": ["가능", "대출 중", "가능"]
    }
    return pd.DataFrame(data)

df = load_data()

# 사이드바에 전체 도서 목록 보여주기 (선택 사항)
with st.sidebar:
    st.header("📖 보유 도서 목록")
    st.dataframe(df, hide_index=True)

# 3. 검색 창 구현
search_query = st.text_input("🔍 책 제목을 입력하세요:", placeholder="예: 해리포터")

# 4. 검색 로직 및 결과 화면 출력
if search_query:  # 사용자가 무언가를 입력했을 때만 실행
    # 입력한 단어가 포함된 책이 있는지 검색 (공백 제거 및 부분 일치 허용)
    result = df[df["책 제목"].str.replace(" ", "").str.contains(search_query.replace(" ", ""))]
    
    if not result.empty:
        st.success(f"'{search_query}' 검색 결과입니다.")
        
        # 검색된 결과를 예쁘게 카드 형태로 출력
        for index, row in result.iterrows():
            with st.container(border=True):
                st.subheader(f"📖 {row['책 제목']}")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.metric(label="📍 책 위치", value=row["책 위치"])
                with col2:
                    # 대출 상태에 따라 글자 색상 다르게 표시
                    if row["대출 상태"] == "가능":
                        st.markdown("🟢 **대출 가능합니다.** 안전하게 빌려 가세요!")
                    else:
                        st.markdown("🔴 **현재 대출 중입니다.** 반납을 기다려주세요.")
    else:
        st.error(f"❌ '{search_query}' 은(는) 저희 도서관에 없는 책입니다. 제목을 다시 확인해 주세요.")