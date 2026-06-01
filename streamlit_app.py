import streamlit as st

# 1. 페이지 설정 (웹 브라우저 탭에 표시될 내용)
st.set_page_config(
    page_title="나의 자기소개 페이지",
    page_icon="✨",
    layout="centered"
)

# 2. 사이드바 - 기본 인적 사항
st.sidebar.header("📋 Profile")
# 이미지 파일이 있다면 주석을 해제하고 경로를 넣으세요.
# st.sidebar.image("your_photo.jpg", width=150) 
name = st.sidebar.text_input("이름", "홍길동")
job = st.sidebar.text_input("직무/역할", "백엔드 개발자")
email = st.sidebar.text_input("이메일", "gildong@example.com")
github = st.sidebar.text_input("GitHub 주소", "https://github.com/")

# 3. 메인 화면 - 타이틀
st.title(f"👋 안녕하세요, {name}입니다!")
st.subheader(f"인생을 코딩하는 **{job}**의 포트폴리오 공간입니다.")
st.write("---")

# 4. 본문 내용 - Tabs 활용으로 깔끔하게 분리
tab1, tab2, tab3 = st.tabs(["💡 소개 & 가치관", "🛠️ 기술 스택", "🚀 프로젝트"])

with tab1:
    st.header("About Me")
    st.write(
        """
        * **성장과 공유**를 최고의 가치로 생각합니다.
        * 복잡한 문제를 단순하고 효율적인 코드로 해결하는 것을 즐깁니다.
        * 다양한 직군과의 **원활한 소통**을 중요하게 여깁니다.
        """
    )
    st.info(f"📧 연락처: {email} | 🌐 GitHub: [{github}]({github})")

with tab2:
    st.header("My Skills")
    
    st.markdown("### **Languages**")
    st.code("Python, Java, JavaScript", language="text")
    
    st.markdown("### **Frameworks & Tools**")
    st.code("Django, Spring Boot, Streamlit, Docker, Git", language="text")
    
    # 역량 수준 시각화 (인터랙티브 요소)
    st.markdown("### **Skill Level**")
    st.text("Python")
    st.progress(90)
    st.text("Django")
    st.progress(80)

with tab3:
    st.header("Projects")
    
    # 첫 번째 프로젝트 expander
    with st.expander("📌 1. 웹 스크래핑 및 시각화 대시보드"):
        st.write("**기간:** 2026.01 ~ 2026.02")
        st.write("**설명:** 데이터 분석을 위해 특정 웹사이트의 데이터를 자동으로 수집하고, 스트림릿을 통해 시각화한 프로젝트입니다.")
        st.caption("사용 기술: Python, BeautifulSoup, Pandas, Streamlit")
        
    # 두 번째 프로젝트 expander
    with st.expander("📌 2. AI 기반 챗봇 서비스 개발"):
        st.write("**기간:** 2025.10 ~ 2025.12")
        st.write("**설명:** OpenAI API를 연동하여 사용자의 질문에 맞춤형 답변을 제공하는 고객 응대 챗봇입니다.")
        st.caption("사용 기술: Python, FastAPI, OpenAI API")

# 5. 하단 푸터
st.write("---")
st.caption(f"© {name}. All rights reserved.")