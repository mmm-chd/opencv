import os
import cv2
import numpy as np

img = cv2.imread(os.path.join("data", "cappy.png"))
assert img is not None, "gambar gagal dimuat"
print(img.shape)
img = cv2.resize(img, (512, 768))

img_edge = cv2.Canny(img, 50, 170)


cv2.imshow("img", img)
cv2.imshow("img_edge", img_edge)
cv2.waitKey(0)