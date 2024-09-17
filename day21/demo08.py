
import cv2


def function1():
    img = cv2.imread("./sachin.jpg")
    print("img type :", type(img))
    print("img dim :", img.ndim)
    print("img shape :", img.shape)
    print("img dtype :", img.dtype)
    print(img)


# function1()


def function2():
    img = cv2.imread("./sachin.png")
    cv2.imshow("Sachin", img)
    # cv2.waitKey(5000) # wait for 5000 ms = 5 sec
    cv2.waitKey(0) # wait until user press any key on that window
    cv2.destroyAllWindows() # release the window


# function2()


def function3():
    img = cv2.imread("./sachin.png")
    img = cv2.resize(img, [640, 480])
    cv2.imshow("Sachin", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# function3()


def function4():
    img = cv2.imread("./sachin.png")
    img = cv2.resize(img, [640, 480])
    cv2.imshow("Sachin Original", img)
    flipped_image = cv2.flip(img, 1) # 0: vertical flip, 1: horizontal flip
    cv2.imshow("Sachin Flipped", flipped_image)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# function4()


def function5():
    img = cv2.imread("./sachin.png")
    img = cv2.resize(img, [640, 480])
    cv2.imshow("Sachin Original", img)
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    print("gray_imag shape :", gray_img.shape)
    cv2.imshow("Sachin Grayscale", gray_img)
    cv2.imwrite("sachin_grayscale.png", gray_img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# function5()


def function6():
    img = cv2.imread("./sachin.png")
    cv2.rectangle(img, (620,170), (720,310), (0,0,255), 4)
    cv2.putText(img, "Sachin Tendulkar", (450,100), cv2.FONT_HERSHEY_COMPLEX, 1, (0,0,255), 3)
    cv2.imshow("Sachin", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# function6()


def function7():
    img = cv2.imread("./sachin.png")
    face_img = img[170:310, 620:720].copy()
    cv2.imshow("Sachin Face", face_img)
    face_blur = cv2.GaussianBlur(face_img, (15,15), 8)
    cv2.imshow("Sachin Face Blur", face_blur)
    img[170:310, 620:720] = face_blur
    cv2.imshow("Sachin", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()


# function7()


