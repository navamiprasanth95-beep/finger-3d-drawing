import cv2
import mediapipe as mp
import numpy as np

camera = cv2.VideoCapture(0)
hands = mp.solutions.hands.Hands(max_num_hands=1)

canvas = None
previous = None
shape = []
show_3d = False
angle_x = 0
angle_y = 0

def draw_3d(frame, points, ax, ay):
    if len(points) < 3:
        return frame

    pts = np.array(points, dtype=np.float32)
    center = pts.mean(axis=0)
    pts -= center

    # Scale and center the shape
    pts *= 0.7

    # Add depth
    front = np.column_stack((pts, np.zeros(len(pts))))
    back = front.copy()
    back[:, 2] = -80

    # Rotate around X and Y axes
    rx, ry = np.radians(ax), np.radians(ay)

    Rx = np.array([
        [1, 0, 0],
        [0, np.cos(rx), -np.sin(rx)],
        [0, np.sin(rx), np.cos(rx)]
    ])

    Ry = np.array([
        [np.cos(ry), 0, np.sin(ry)],
        [0, 1, 0],
        [-np.sin(ry), 0, np.cos(ry)]
    ])

    front = front @ Rx.T @ Ry.T
    back = back @ Rx.T @ Ry.T

    def project(vertices):
        return np.column_stack((
            vertices[:, 0] + frame.shape[1] // 2,
            vertices[:, 1] + frame.shape[0] // 2
        )).astype(np.int32)

    f = project(front)
    b = project(back)

    # Filled front face and back face
    cv2.fillPoly(frame, [f], (255, 100, 30))
    cv2.fillPoly(frame, [b], (180, 50, 20))

    # Connect the faces
    for p1, p2 in zip(f, b):
        cv2.line(frame, tuple(p1), tuple(p2),
                 (0, 255, 255), 2)

    cv2.polylines(frame, [f], True, (255, 255, 255), 2)
    return frame


while True:
    success, frame = camera.read()
    if not success:
        break

    frame = cv2.flip(frame, 1)

    if canvas is None:
        canvas = np.zeros_like(frame)

    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        hand = result.multi_hand_landmarks[0]
        index = hand.landmark[8]
        thumb = hand.landmark[4]

        x = int(index.x * frame.shape[1])
        y = int(index.y * frame.shape[0])

        if show_3d:
            angle_y = (index.x - 0.5) * 360
            angle_x = (index.y - 0.5) * 180
        else:
            pinch = np.hypot(
                index.x - thumb.x,
                index.y - thumb.y
            ) < 0.05

            if pinch:
                if previous:
                    cv2.line(canvas, previous, (x, y),
                             (255, 100, 30), 4)
                    shape.append((x, y))
                else:
                    shape.append((x, y))
                previous = (x, y)
            else:
                previous = None

        cv2.circle(frame, (x, y), 7, (0, 255, 0), -1)

    if show_3d:
        frame = draw_3d(frame, shape, angle_x, angle_y)
        cv2.putText(frame, "Move finger to rotate | D: draw again",
                    (15, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 255, 0), 2)
    else:
        frame = cv2.add(frame, canvas)
        cv2.putText(frame, "Pinch to draw | S: 3D",
                    (15, 30), cv2.FONT_HERSHEY_SIMPLEX,
                    0.6, (0, 255, 0), 2)

    cv2.imshow("Finger Controlled 3D", frame)
    key = cv2.waitKey(1) & 0xFF

    if key == ord("s"):
        show_3d = True
    elif key == ord("d"):
        show_3d = False
        canvas[:] = 0
        shape = []
        previous = None
    elif key == ord("c"):
        canvas[:] = 0
        shape = []
        previous = None
        show_3d = False
    elif key == ord("q"):
        break

camera.release()
hands.close()
cv2.destroyAllWindows()