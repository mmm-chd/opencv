import os

import cv2

# read image
image_path = os.path.join('.', 'data', 'bear.jpeg')

img = cv2.imread(image_path)
assert img is not None, "gambar gagal dimuat"

# write image
cv2.imwrite(os.path.join('.', 'data', 'bear_out.jpeg'), img)

# visualize image

cv2.imshow('image', img)
cv2.waitKey(0)