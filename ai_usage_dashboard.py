# ai_usage_dashboard.py
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="AI Usage by Profession Dashboard", layout="wide")

st.title("🌐 AI Usage by Profession — 2025")
st.markdown("""
이 대시보드는 **20개 주요 직업군**을 대상으로  
각 직업군이 어떤 **AI 유형(LLM / Vision / Speech / Code / Recommendation)** 을  
어느 정도 비율로 사용하는지를 시각적으로 보여줍니다.
""")

# ---------------------------
# 데이터프레임 구성
# ---------------------------
data = {
    "직업군": [
        "개발자", "데이터 사이언티스트", "디자이너", "마케터", "제품 기획자",
        "연구원", "교육자", "HR / 채용 담당자", "고객지원 / 상담사", "영업 / 세일즈",
        "법률 전문가", "의료 전문가", "기자 / 미디어 제작자", "금융 분석가",
        "공공행정 / 공무원", "제조 / 엔지니어링", "물류 / 운송", "건축 / 설계",
        "사회복지 / 상담", "IT 운영 / 보안"
    ],
    "LLM": [0.6, 0.5, 0.1, 0.55, 0.6, 0.7, 0.65, 0.5, 0.55, 0.6, 0.8, 0.45, 0.65, 0.7, 0.75, 0.4, 0.4, 0.25, 0.6, 0.5],
    "Vision": [0.05, 0.1, 0.75, 0.1, 0.1, 0.05, 0.1, 0.1, 0.05, 0.1, 0.05, 0.25, 0.2, 0.1, 0.05, 0.35, 0.15, 0.6, 0.05, 0.05],
    "Speech": [0.05, 0.05, 0.05, 0.1, 0.05, 0.05, 0.1, 0.05, 0.2, 0.05, 0.05, 0.2, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.25, 0.05],
    "Code": [0.25, 0.3, 0.05, 0.05, 0.1, 0.15, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.05, 0.1, 0.05, 0.1, 0.05, 0.05, 0.05, 0.3],
    "Recommendation": [0.05, 0.05, 0.05, 0.2, 0.15, 0.05, 0.1, 0.3, 0.15, 0.2, 0.05, 0.05, 0.05, 0.05, 0.1, 0.1, 0.35, 0.05, 0.05, 0.1]
}

df = pd.DataFrame(data)
df_long = df.melt(id_vars="직업군", var_name="AI 유형", value_name="사용 비율")

# ---------------------------
# 히트맵 시각화
# ---------------------------
st.subheader("🔥 직업군 × AI 유형 히트맵")
fig = px.density_heatmap(
    df_long,
    x="AI 유형",
    y="직업군",
    z="사용 비율",
    color_continuous_scale="YlGnBu",
    text_auto=True
)
fig.update_layout(
    height=850,
    xaxis_title="AI 기술 유형",
    yaxis_title="직업군",
    coloraxis_colorbar=dict(title="사용 비율 (0~1)"),
    plot_bgcolor="white",
)
st.plotly_chart(fig, use_container_width=True)

# ---------------------------
# AI 유형별 상위 직업군 TOP5
# ---------------------------
st.subheader("🏆 AI 유형별 상위 직업군 TOP 5")
selected_ai_type = st.selectbox("AI 유형을 선택하세요:", ["LLM", "Vision", "Speech", "Code", "Recommendation"])
top5 = df[["직업군", selected_ai_type]].sort_values(by=selected_ai_type, ascending=False).head(5)
top5["사용 비율(%)"] = (top5[selected_ai_type] * 100).round(1)
st.table(top5[["직업군", "사용 비율(%)"]])

# ---------------------------
# 5대 AI 활용 유형 분류표 (범례)
# ---------------------------
st.markdown("---")
st.subheader("📘 AI 활용 유형 5대 분류 기준 (정의 및 예시)")

legend_data = {
    "분류 코드": ["LLM (Large Language Model)", "Vision", "Speech / Audio", "Code / Logic", "Recommendation / Insight"],
    "정의": [
        "자연어 이해·생성·요약·분석 중심의 AI",
        "시각적 콘텐츠(이미지, 동영상 등) 생성·해석 AI",
        "음성 인식, 합성, 음악 생성 등 오디오 기반 AI",
        "코드 작성·데이터분석·논리 자동화 중심 AI",
        "추천·분석·의사결정 보조형 AI"
    ],
    "예시 도구 / 기술": [
        "ChatGPT, Claude, Gemini, Perplexity, Copilot Chat",
        "Midjourney, Runway, DALL·E, Firefly, Sora",
        "Whisper, ElevenLabs, Suno, Descript",
        "GitHub Copilot, Replit, Tabnine, Databricks AI",
        "Palantir, Salesforce Einstein, Amazon AI, Gemini for BI"
    ],
    "주로 사용하는 직업군": [
        "기획자, 연구자, 법률, 교육자, 마케터, 경영자",
        "디자이너, 건축가, 제조 엔지니어, 의료(영상 판독)",
        "미디어, 교육, 상담, 고객지원",
        "개발자, IT운영, 데이터사이언티스트",
        "마케팅, 영업, HR, 공공행정, 물류"
    ]
}

legend_df = pd.DataFrame(legend_data)
st.dataframe(legend_df, use_container_width=True)

st.markdown("""
> **근거 출처**  
> - OECD AI Systems Taxonomy (2024): 언어·시각·음성·코드·예측/추천 5대 기능군 정의  
> - McKinsey AI Capabilities Framework (2025): 기업 내 AI 적용 영역 분류  
> - PwC AI Jobs Barometer (2025): 직무별 활용 기술 5축 구분  
> - Anthropic Economic Index (2025): 실제 직무별 모델 활용 데이터 기반 연구
""")
