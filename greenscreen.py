import cv2
import numpy as np

video=cv2.VideoCapture("videos/green.mp4")
bg=0
for i in range(60):
    ret,bg=video.read()
# video=cv2.VideoCapture(0)
while video.isOpened():
    ret,img=video.read()
    hsv=cv2.cvtColor(img,cv2.COLOR_BGR2HSV)
    lower=np.array([60,100,100])
    upper=np.array([90,255,255])
    mask=cv2.inRange(hsv,lower,upper)
    mask1=cv2.bitwise_not(mask)
    result=cv2.bitwise_and(bg,bg,mask=mask)
    result1=cv2.bitwise_and(img,img,mask=mask1)
    output=cv2.addWeighted(result,1,result1,1,0)
    cv2.imshow("video",output)
    
    k=cv2.waitKey(10)
    if k == 27:
        break