import cv2
try:

    ipt = input("Give hare your file location : ")

    img = cv2.imread(ipt)  # load

    img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)  # convert grayscale


    im = input("Do you Want Gray Image ?(Y/N) : ")
    if im == "Y":
            cv2.imshow("img", img)  # show
            cv2.waitKey(0)
            cv2.destroyAllWindows()
    else:
            g_p = input("Give your file location: ")
            save_path = g_p
            if save_path is None:
                print("Image not saved")


            else:
                cv2.imwrite(save_path, img)  # save
                print("Image saved Successfully")

except Exception as e:
    print(e)













