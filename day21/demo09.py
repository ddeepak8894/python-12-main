import cv2


def function1():
    capture = cv2.VideoCapture("./neeraj.mp4")
    print("capture type :", type(capture))
    print("Width :", capture.get(cv2.CAP_PROP_FRAME_WIDTH))
    print("Height :", capture.get(cv2.CAP_PROP_FRAME_HEIGHT))
    print("FPS :", capture.get(cv2.CAP_PROP_FPS))
    print("Frame Rate (ms):", 1000 / capture.get(cv2.CAP_PROP_FPS))
    capture.release()


# function1()


def function2():
    capture = cv2.VideoCapture("./neeraj.mp4")
    delay = int(1000 / capture.get(cv2.CAP_PROP_FPS))
    while capture.isOpened():
        status, img = capture.read()
        if status:
            cv2.imshow("Neeraj", img)
        key = cv2.waitKey(delay) & 0xFF # retrieve last 8 bits of ret value
        if key == ord('q'): # if key code is of "q" key on keyboard
            break
    cv2.destroyAllWindows()
    capture.release()


# function2()


def function3():
    capture = cv2.VideoCapture("./neeraj.mp4")
    delay = int(1000 / capture.get(cv2.CAP_PROP_FPS))
    while capture.isOpened():
        status, img = capture.read()
        if status:
            img = cv2.resize(img, (640, 360))
            cv2.imshow("Neeraj", img)
            img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            cv2.imshow("Neeraj B&W", img_gray)
        key = cv2.waitKey(delay) & 0xFF # retrieve last 8 bits of ret value
        if key == ord('q'): # if key code is of "q" key on keyboard
            break
    cv2.destroyAllWindows()
    capture.release()


# function3()


def function4():
    capture = cv2.VideoCapture(0)
    delay = int(1000 / capture.get(cv2.CAP_PROP_FPS))
    while capture.isOpened():
        status, img = capture.read()
        if status:
            cv2.imshow("Webcam", img)
        key = cv2.waitKey(delay) & 0xFF # retrieve last 8 bits of ret value
        if key == ord('q'): # if key code is of "q" key on keyboard
            break
    cv2.destroyAllWindows()
    capture.release()


# function4()


def function5():
    capture = cv2.VideoCapture(0)
    delay = int(1000 / capture.get(cv2.CAP_PROP_FPS))
    while capture.isOpened():
        status, img = capture.read()
        if status:
            cv2.imshow("Webcam", img)
            img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
            cv2.imshow("Webcam B&W", img_gray)
        key = cv2.waitKey(delay) & 0xFF # retrieve last 8 bits of ret value
        if key == ord('q'): # if key code is of "q" key on keyboard
            break
    cv2.destroyAllWindows()
    capture.release()


# function5()


def function6():
    capture = cv2.VideoCapture(0)
    face_classifier = cv2.CascadeClassifier("./haarcascade_frontalface_default.xml")
    eyes_classifier = cv2.CascadeClassifier("./haarcascade_eye.xml")
    delay = int(1000 / capture.get(cv2.CAP_PROP_FPS))
    while capture.isOpened():
        status, img = capture.read()
        if status:
            faces = face_classifier.detectMultiScale(img)
            for face in faces:
                x, y, w, h = face  # topleft x, topleft y, width, height
                cv2.rectangle(img, (x,y), (x+w,y+h), (255,0,255), 4)
                face_img = img[y:y+h//2, x:x+w]
                eyes = eyes_classifier.detectMultiScale(face_img)
                for eye in eyes:
                    ex, ey, ew, eh = eye  # topleft x, topleft y, width, height
                    cv2.rectangle(img, (x+ex,y+ey), (x+ex+ew,y+ey+eh), (0,255,255), 2)
            cv2.imshow("Webcam", img)
        key = cv2.waitKey(delay) & 0xFF # retrieve last 8 bits of ret value
        if key == ord('q'): # if key code is of "q" key on keyboard
            break
    cv2.destroyAllWindows()
    capture.release()



function6()
