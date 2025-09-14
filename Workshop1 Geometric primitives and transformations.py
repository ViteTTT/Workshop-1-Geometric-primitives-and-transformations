
import cv2
import numpy as np

# Global variables
drawing = False
ix, iy = -1, -1
rect = None
background = np.ones((600, 800, 3), np.uint8) * 255  # Function 1: White background


# Mouse callback function
def draw_rectangle(event, x, y, flags, param):
    global ix, iy, drawing, rect, background

    if event == cv2.EVENT_LBUTTONDOWN:
        drawing = True
        ix, iy = x, y

    elif event == cv2.EVENT_MOUSEMOVE:
        if drawing:
            temp = background.copy()
            cv2.rectangle(temp, (ix, iy), (x, y), (0, 0, 0), 2)
            cv2.imshow("Geometric Transformations", temp)

    elif event == cv2.EVENT_LBUTTONUP:
        drawing = False
        rect = [(ix, iy), (x, y)]
        cv2.rectangle(background, rect[0], rect[1], (0, 0, 0), 2)
        cv2.imshow("Geometric Transformations", background)


# Function 3: Translation
def translate(img, rect, tx, ty):
    if rect is None:
        return img
    (x1, y1), (x2, y2) = rect
    translated = img.copy()
    cv2.rectangle(translated, (x1 + tx, y1 + ty), (x2 + tx, y2 + ty), (255, 0, 0), 2)
    return translated


# Function 4: Rotation
def rotate(img, rect, angle):
    if rect is None:
        return img
    (x1, y1), (x2, y2) = rect
    center = ((x1 + x2) // 2, (y1 + y2) // 2)
    rot_mat = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(img, rot_mat, (img.shape[1], img.shape[0]), borderValue=(255, 255, 255))
    return rotated


# Function 5: Scaling
def scale(img, rect, fx, fy):
    if rect is None:
        return img
    (x1, y1), (x2, y2) = rect
    w, h = abs(x2 - x1), abs(y2 - y1)
    scaled_w, scaled_h = int(w * fx), int(h * fy)
    scaled = img.copy()
    cv2.rectangle(scaled, (x1, y1), (x1 + scaled_w, y1 + scaled_h), (0, 255, 0), 2)
    return scaled


def main():
    global background, rect
    cv2.namedWindow("Geometric Transformations")
    cv2.setMouseCallback("Geometric Transformations", draw_rectangle)

    while True:
        cv2.imshow("Geometric Transformations", background)
        key = cv2.waitKey(1) & 0xFF

        if key == 27:  # ESC to exit
            break
        elif key == ord("t"):  # Translation
            tx, ty = 50, 30
            transformed = translate(background, rect, tx, ty)
            cv2.imshow("Geometric Transformations", transformed)
        elif key == ord("r"):  # Rotation
            angle = 45
            transformed = rotate(background, rect, angle)
            cv2.imshow("Geometric Transformations", transformed)
        elif key == ord("s"):  # Scaling
            fx, fy = 1.5, 1.5
            transformed = scale(background, rect, fx, fy)
            cv2.imshow("Geometric Transformations", transformed)

    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
