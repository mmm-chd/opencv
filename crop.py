import os

import cv2

img = cv2.imread(os.path.join('data', 'bear.jpeg'))

print(img.shape)

cropped_img = img[50:600, 100:600]

cv2.imshow('img', img)
cv2.imshow('cropped_img', cropped_img)
cv2.waitKey(0)