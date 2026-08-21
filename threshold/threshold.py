import os

import cv2

img = cv2.imread(os.path.join('data', 'bear.jpeg'))
assert img is not None, "gambar gagal dimuat"

img_grey = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

ret, thresh = cv2.threshold(img_grey, 80, 255, cv2.THRESH_BINARY)   

thresh = cv2.blur(thresh, (10,10))   
ret, thresh = cv2.threshold(thresh, 80, 255, cv2.THRESH_BINARY)   

cv2.imshow("img_grey", img_grey)
cv2.imshow("thresh", thresh)
cv2.waitKey(0)