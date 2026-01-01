import cv2

# Read image
img = cv2.imread("tiger.jpg")

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Smooth the image (important step)
blur = cv2.GaussianBlur(gray, (5,5), 0)

# Edge detection on smooth image
edges = cv2.Canny(blur, 50, 150)

# Invert edges
sketch = 255 - edges

# Show results
cv2.imshow("Original", img)
cv2.imshow("Blurred", blur)
cv2.imshow("Sketch", sketch)
cv2.waitKey(0)
cv2.destroyAllWindows()