# Face Beauty Filter 📸

사진을 업로드하면 **피부 보정, 눈 키우기, 턱선 다듬기**를 자동으로 해주는 얼굴 보정 프로그램입니다.
OpenCV로 얼굴을 찾아 피부를 매끈하게 하고, MediaPipe로 눈과 턱선 위치를 찾아 해당 부분만 자연스럽게 변형합니다.
아이폰 사진(HEIC)도 그대로 넣을 수 있습니다.

## 데모

![demo](demo.png)

## 주요 기능

| 기능 | 방법 |
|---|---|
| 피부 보정 | OpenCV Haar Cascade로 얼굴 인식 → 얼굴 영역에만 Bilateral Filter 적용 (윤곽은 유지, 피부 결만 매끈하게) |
| 눈 키우기 | MediaPipe Face Landmarker로 눈동자 위치 검출 → 눈 주변을 돋보기처럼 국소 확대 (`cv2.remap`) |
| 턱선 다듬기 | MediaPipe로 턱선 점 검출 → 코 방향으로 살짝 당기는 국소 변형 (포토샵 '픽셀 유동화' 원리) |
| HEIC 지원 | pillow-heif로 아이폰 사진을 읽어서 OpenCV 형식으로 변환 |

## 사용한 패키지와 버전

| 패키지 | 버전 |
|---|---|
| opencv-python | 4.14.0 |
| mediapipe | 1.3.0 |
| numpy | 2.4.6 |
| Pillow | 11.3.0 |
| pillow-heif | 1.9.0 |
| matplotlib | 3.10.0 |

Google Colab 기준으로 opencv-python, numpy, Pillow, matplotlib은 기본 설치되어 있고, 나머지는 노트북 첫 셀에서 설치합니다.

```bash
pip install mediapipe pillow-heif
```

## 실행 방법

1. `face_beauty_filter.ipynb`를 Google Colab에서 엽니다.
2. 위에서부터 셀을 순서대로 실행합니다.
   1. 패키지 설치 및 MediaPipe 얼굴 랜드마크 모델(`face_landmarker.task`) 다운로드
   2. 사진 업로드 (jpg, png, HEIC 가능)
   3. 피부 보정 함수 정의
   4. 랜드마크 검출 및 눈/턱선 보정 함수 정의
   5. 보정 실행 및 전/후 비교
3. 보정 강도는 실행 셀에서 조절할 수 있습니다.

```python
step1 = smooth_skin(img, strength=0.8)        # 피부 (0 ~ 1)
step2 = big_eyes(step1, pts, strength=0.065)  # 눈 (자연스러운 범위: 0.05 ~ 0.15)
final = slim_face(step2, pts, strength=0.015) # 턱선 (자연스러운 범위: 0.01 ~ 0.05)
```

값을 너무 크게 하면 배경이 휘거나 어색해 보일 수 있습니다.

## 참고 자료

- [MediaPipe Face Landmarker 가이드 (Python)](https://ai.google.dev/edge/mediapipe/solutions/vision/face_landmarker/python)
- [OpenCV 공식 문서: Cascade Classifier (얼굴 인식)](https://docs.opencv.org/4.x/db/d28/tutorial_cascade_classifier.html)
- [OpenCV 공식 문서: bilateralFilter, remap](https://docs.opencv.org/4.x/d4/d86/group__imgproc__filter.html)
- [pillow-heif (PyPI)](https://pypi.org/project/pillow-heif/)
