import cv2
import numpy as np

print("OpenCV 版本:", cv2.__version__)

img = np.zeros((200, 200, 3), dtype=np.uint8)
img[:] = (0, 255, 0)

print("图片尺寸:", img.shape)
print("第一个像素值:", img[0, 0])

cv2.imwrite("test_output.jpg", img)
print("测试成功，图片已保存！")
