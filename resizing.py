import os

import cv2

img = cv2.imread(os.path.join('data', 'bear.jpeg'))
assert img is not None, "gambar gagal dimuat"

resized_image = cv2.resize(img, (640, 480))

print(img.shape)
print(resized_image.shape)

cv2.imshow('img', img)
cv2.imshow('resized_image', resized_image)
cv2.waitKey(0)