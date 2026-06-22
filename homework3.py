import cv2

image1= cv2.imread('lesson3/dog_400pixel.jpg',1)
image2= cv2.imread('lesson3/plant_400pixel.jpg',1)

subtracted_image=cv2.subtract(image1,image2)
cv2.imshow('subtracted_image',subtracted_image)
cv2.waitKey(0)

subtracted_image2=cv2.subtract(image2,image1)
cv2.imshow('subtracted_image2',subtracted_image2)
cv2.waitKey(0)

#added_image=cv2.addWeighted(image1,0.5,image2,0.5)
#cv2.imshow('added_image',added_image)
#cv2.waitKey(0)

cv2.destroyAllWindows()






























