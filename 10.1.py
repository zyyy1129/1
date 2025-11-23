import cv2
from loguru import logger 

img = cv2.imread("D:/zzz/data2/2-4.jpg")

gray=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)

logger.info("边缘检测")
pic0 = cv2.GaussianBlur(gray, (3,3),0)
edges = cv2.Canny(pic0, 30, 100)
edges1 = cv2.GaussianBlur(edges, (9,9),0)
edges1 = cv2.resize(edges1,None,fx=0.4,fy=0.4)

logger.info("轮廓检测")
img2=edges1.copy()
contours, hierarchy = cv2.findContours(img2,mode=cv2.RETR_EXTERNAL,method=cv2.CHAIN_APPROX_NONE)
img=cv2.resize(img,None,fx=0.4,fy=0.4)
img_contours = img.copy()
cv2.drawContours(img_contours, contours, contourIdx=-1, color=(0, 0, 255), thickness=1)

# Canny边缘
cv2.imshow("Edges",edges1)
# 轮廓检测结果
cv2.imshow("Contours",img_contours)

cv2.waitKey(0)