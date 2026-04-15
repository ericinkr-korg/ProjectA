import streamlit as st
from PIL import Image
import numpy as np

# --- 1. 화면 설정 (모바일 최적화) ---
st.set_page_config(layout="centered", page_title="농산물 입고 검수 시스템")

st.title("🍎 농산물 품질 검수 (모바일)")
st.write("입고된 상품의 사진을 촬영하여 검수해 주세요.")

# --- 2. [핵심] 스마트폰 카메라 입력 기능 ---
# 모바일에서 접속 시 'Take a picture' 버튼을 누르면 카메라 앱이 실행됩니다.
captured_image = st.camera_input("상품 사진 촬영")

# --- 3. [임시] 품질 판단 가짜 AI 함수 ---
# 실제로는 여기에 학습된 딥러닝 모델(PyTorch, TensorFlow 등)을 로드하여 사용해야 합니다.
# 지금은 시연을 위해 간단한 논리로 부적합 여부를 판단합니다.
def judge_quality_mock(image):
    # 이미지를 넘파이 배열로 변환
    img_array = np.array(image)
    # 단순히 이미지의 평균 밝기를 계산 (예시: 너무 어두우면 상한 것으로 간주)
    avg_brightness = np.mean(img_array)

    if avg_brightness > 100: # 밝기가 일정 수준 이상이면 적합 (예시)
        return True, "정상 상품입니다."
    elif avg_brightness > 50:
        return False, "크기 미달 및 변색 의심 (B급)"
    else:
        return False, "심각한 변색 또는 부패 의심 (C급)"

# --- 4. 결과 출력 및 처리 ---
if captured_image:
    # 촬영된 이미지를 PIL 이미지로 열기
    img = Image.open(captured_image)

    # 화면에 촬영된 사진 시각화
    st.image(img, caption="촬영된 사진", use_column_width=True)

    with st.spinner('품질을 분석 중입니다...'):
        # 임시 판단 함수 호출
        is_suitable, message = judge_quality_mock(img)

    # 결과 표출 (스타일 적용)
    st.subheader("검수 결과")
    if is_suitable:
        st.success(f"✅ 적합: {message}")
        st.balloons() # 축하 효과 (옵션)
    else:
        st.error(f"❌ 부적합: {message}")
        st.warning("⚠️ 해당 상품은 별도 분류 공간으로 이동해 주세요.")
