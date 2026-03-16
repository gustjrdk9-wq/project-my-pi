print("드디어 파이썬 시작한다!")
import cv2
import numpy as np

# 1. 카메라 설정 (Raspberry Pi 카메라 또는 USB 웹캠)
cap = cv2.VideoCapture(0)

# 기준이 되는 이미지(템플릿)를 불러옵니다. 
# (미리 찍어둔 OK 제품 사진 파일 경로를 적어주세요)
template = cv2.imread('template_ok.jpg', 0)
if template is not None:
    w, h = template.shape[::-1]
else:
    print("기준 이미지(template_ok.jpg)를 찾을 수 없습니다.")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # 회색조로 변환하여 매칭 속도 향상
    gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    if template is not None:
        # 2. 패턴 매칭 수행
        res = cv2.matchTemplate(gray_frame, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(res)

        # 3. 판정 임계값 설정 (예: 80% 이상 일치하면 OK)
        threshold = 0.8
        if max_val >= threshold:
            # OK 판정: 녹색 사각형과 원 그리기
            top_left = max_loc
            bottom_right = (top_left[0] + w, top_left[1] + h)
            cv2.rectangle(frame, top_left, bottom_right, (0, 255, 0), 2)
            cv2.putText(frame, "OK", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
            cv2