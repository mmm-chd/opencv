import os

import cv2

img = cv2.imread(os.path.join('data', 'bear.jpeg'))
assert img is not None, "gambar gagal dimuat"

img_grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

adaptive_thresh = cv2.adaptiveThreshold(img_grey, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 21, 30)   
ret, thresh = cv2.threshold(img_grey, 80, 255, cv2.THRESH_BINARY)   

cv2.imshow("img_grey", img_grey)
cv2.imshow("thresh", thresh)
cv2.imshow("adaptive_thresh", adaptive_thresh)
cv2.waitKey(0)