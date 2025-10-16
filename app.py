import cv2

image = cv2.imread('flower.jpg')

if image is None:
    print("❌ Error: Image not found! Please place 'flower.jpg' in the same folder.")
    exit()


gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

lab = cv2.cvtColor(image, cv2.COLOR_BGR2LAB)

cropped = image[50:250, 100:300]

cv2.imshow("Original Image", image)
cv2.imshow("Grayscale", gray)
cv2.imshow("HSV", hsv)
cv2.imshow("LAB", lab)
cv2.imshow("Cropped Portion", cropped)

cv2.imwrite("gray_image.jpg", gray)
cv2.imwrite("hsv_image.jpg", hsv)
cv2.imwrite("lab_image.jpg", lab)
cv2.imwrite("cropped_image.jpg", cropped)

print("✅ All images processed and saved successfully!")

cv2.waitKey(0)
cv2.destroyAllWindows()
