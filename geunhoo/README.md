# Image to Palette 🎨

**OpenCV를 활용한 사진 기반 디자인 컬러 팔레트 추천 웹앱**

사진을 업로드하면 대표 색상 5개를 추출하고, 사진의 밝기를 분석하여 PPT·포스터·카드뉴스에 활용할 배경색, 글자색, 강조색을 제안합니다. 미리보기와 팔레트 이미지를 PNG 파일로 내려받을 수 있습니다.

## 주요 기능

1. JPG/PNG 이미지 업로드
2. OpenCV K-means 기반 대표 색상 추출 및 비율 추정
3. 이미지 평균 밝기 분석
4. 대비율을 고려한 배경·제목·강조 색상 추천
5. PPT 색상 적용 예시 및 팔레트 PNG 저장

> 색상 추천은 대표 색상과 대비율에 기반한 **규칙 기반 추천**입니다. 인공지능이 디자인의 미적 적합성을 판별하는 기능은 아닙니다. 단색 이미지의 경우 5개 미만의 색상이 나올 수 있습니다.

## 실행 방법

Python 3.10 이상 권장

```bash
cd geunhoo
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

명령어 실행 후 표시되는 로컬 URL(일반적으로 `http://localhost:8501`)을 브라우저에서 열고 이미지를 업로드합니다. 별도 API 키가 필요하지 않습니다.

## 주요 파일

- `app.py`: Streamlit 웹 화면 및 PNG 다운로드 기능
- `palette.py`: 색상 추출, 밝기·대비 분석, 디자인 색상 추천, 이미지 생성
- `requirements.txt`: 설치할 라이브러리 목록
- `examples/sample.png`: 테스트용 예시 이미지
- `examples/sample_palette.png`: 예시 이미지의 분석 결과
- `examples/sample_slide.png`: 예시 색상으로 만든 슬라이드 미리보기

## 사용 패키지

- Python 3
- `streamlit`: 웹앱 화면
- `opencv-python-headless` (`cv2`): 이미지 크기 조정, K-means 색상 군집화, 밝기 분석
- `numpy`: 픽셀 배열 및 수치 계산
- `Pillow`: 이미지 입출력, 결과 이미지 생성

설치 가능한 버전 범위는 `requirements.txt`에 명시했습니다. 개발 환경 검증 버전은 아래 '실행 검증' 참고.

## 실행 예시

테스트용 컬러 이미지:

![예시 사진](examples/sample.png)

대표 색상 분석 및 HEX 코드:

![컬러 팔레트](examples/sample_palette.png)

PPT 슬라이드 색상 적용 미리보기:

![슬라이드 미리보기](examples/sample_slide.png)

## 구현 방법

이미지를 RGB 픽셀로 변환하고 필요한 경우 축소한 후 최대 16,000개 픽셀을 샘플링합니다. OpenCV의 `cv2.kmeans()`로 5개 색상 군집 중심을 구하고 비율을 추정합니다. 색의 상대 휘도와 대비비를 계산해 배경·글자·강조 색상을 배정합니다. 일반 텍스트 대비 4.5:1을 만족하는 이미지 색상이 없으면 읽기 쉬운 검정/흰색 계열 글자를 사용합니다.

## 실행 검증

- OpenCV 색상 추출 및 PNG 생성 코드를 실제 실행하여 테스트용 이미지 분석 결과를 생성했습니다.
- Streamlit 웹 UI는 사용자 환경에서 `python -m streamlit run app.py` 실행 후 최종 확인이 필요합니다.

## 참고 자료

- [OpenCV K-means Clustering](https://docs.opencv.org/4.x/d1/d5c/tutorial_py_kmeans_opencv.html)
- [Streamlit documentation](https://docs.streamlit.io/)
- [Pillow documentation](https://pillow.readthedocs.io/)
- [WCAG contrast ratio](https://www.w3.org/WAI/WCAG21/Understanding/contrast-minimum.html)

본 프로젝트는 위 오픈소스 라이브러리를 사용하여 작성했습니다. 예제용 이미지는 프로젝트 내에서 직접 생성한 샘플입니다.
