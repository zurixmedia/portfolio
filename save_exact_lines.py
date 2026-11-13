import cv2
import numpy as np

# Load ref_hero_headline_hi.png
img = cv2.imread('ref_hero_headline_hi.png')
print('Loaded ref headline image:', img.shape)

# Let's save line 1, line 2, line 3 at 2x resolution
h, w = img.shape[:2]

l1 = img[0:int(h*0.38), 0:w]
l2 = img[int(h*0.30):int(h*0.68), 0:w]
l3 = img[int(h*0.58):h, 0:w]

cv2.imwrite('exact_line1.png', l1)
cv2.imwrite('exact_line2.png', l2)
cv2.imwrite('exact_line3.png', l3)

print("Saved exact_line1.png, exact_line2.png, exact_line3.png")

