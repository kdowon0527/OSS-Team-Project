
import streamlit as st
from transformers import pipeline

# 페이지 설정
st.set_page_config(
    page_title="AI 한국어 감정 분석기",
    page_icon="💬",
    layout="centered"
)

# 제목
st.title("💬 AI 한국어 감정 분석기")
st.write(
    "Hugging Face Transformers를 활용하여 "
    "한국어 문장의 감정을 분석하는 프로그램입니다."
)

st.divider()

# AI 모델 불러오기
@st.cache_resource
def load_model():
    model_name = "blockenters/finetuned-nsmc-sentiment"

    classifier = pipeline(
        "sentiment-analysis",
        model=model_name
    )

    return classifier


# 문장 입력
st.subheader("문장 입력")

user_text = st.text_area(
    "감정을 분석하고 싶은 문장을 입력하세요.",
    placeholder="예: 오늘 정말 행복하고 즐거운 하루였어!",
    height=120
)

# 감정 분석 버튼
if st.button("감정 분석하기", use_container_width=True):

    if not user_text.strip():
        st.warning("분석할 문장을 입력해 주세요.")

    else:
        try:
            with st.spinner("AI가 감정을 분석하고 있습니다..."):

                classifier = load_model()
                result = classifier(user_text)[0]

                label = result["label"].upper()
                score = result["score"]

            # 분석 결과 구분
            if "POSITIVE" in label or label == "LABEL_1":
                emotion = "긍정 😊"
                description = "긍정적인 감정이 담긴 문장입니다."

            elif "NEGATIVE" in label or label == "LABEL_0":
                emotion = "부정 😞"
                description = "부정적인 감정이 담긴 문장입니다."

            else:
                emotion = label
                description = "모델이 예측한 감정입니다."

            # 결과 출력
            st.divider()
            st.subheader("분석 결과")

            st.success(f"감정 분석 결과: {emotion}")

            st.write(description)

            st.metric(
                label="모델 예측 점수",
                value=f"{score * 100:.2f}%"
            )

            st.progress(float(score))

            # 상세 정보
            with st.expander("상세 분석 정보"):
                st.write("입력 문장:", user_text)
                st.write("모델 결과:", label)
                st.write("예측 점수:", round(score, 4))

        except Exception as e:
            st.error("감정 분석 중 오류가 발생했습니다.")
            st.write(str(e))


# 하단 설명
st.divider()

st.caption(
    "본 프로그램은 Hugging Face의 "
    "BERT 기반 한국어 감정 분석 모델을 활용합니다."
)

