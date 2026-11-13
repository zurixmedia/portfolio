import cv2
import numpy as np

for num, fname in [(1, 'exact_line1.png'), (2, 'exact_line2.png'), (3, 'exact_line3.png')]:
    img = cv2.imread(fname)
    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    # The text is either white on dark, or black on colored badge
    # Let's extract white text (brightness > 200)
    white_mask = (gray > 180).astype(np.uint8) * 255
    # Let's extract black text inside badge (saturation > 50 and gray < 50)
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    sat = hsv[:, :, 1]
    val = hsv[:, :, 2]
    badge_text_mask = ((val < 60) & (img[:, :, 0] < 50)).astype(np.uint8) * 255

    # Combined mask
    combined = cv2.bitwise_or(white_mask, badge_text_mask)
    cv2.imwrite(f'mask_line{num}.png', combined)
    print(f'Wrote mask_line{num}.png')

print("Done mask generation")

