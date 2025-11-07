import cv2 
import numpy as np
import pyautogui

SCREE_SIZE = (1920, 1000)
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter('gravavao.avi', fourcc, 20.0, (SCREE_SIZE))

while True:
    img = pyautogui.screenshot()
    frame = np.array(img)
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    out.write(frame)

    if cv2.waitKey(1) == ord('q'):
        break

cv2.destroyAllWindows()
out.release()