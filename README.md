# finger-3d-drawing
Draw in the air with hand gestures and view it as a 3D-style shape | Python, OpenCV, MediaPipe.
# Finger-Controlled 3D Drawing

Draw in the air with hand gestures and view your drawing as a 3D-style shape, using only a webcam.

## Demo


<img width="901" height="506" alt="Screenshot 2026-11-27 203022" src="https://github.com/user-attachments/assets/3fb36c9a-a1f8-4df2-972d-52dcb3e18fd7" />

## How it works

1. The webcam captures live video.
2. MediaPipe detects the hand and its landmarks.
3. Pinching the thumb and index finger together starts drawing, and the index fingertip's path becomes the drawing.
4. Pressing **S** turns the drawing into a coloured, 3D-style extruded shape.
5. Moving the index finger changes the viewing angle.

Note: this is a 2D projection-based depth effect, not a full 3D mesh.

## Controls

| Key / Action | Function |
| --- | --- |
| Pinch thumb and index finger | Draw with fingertip movement |
| S | Show the 3D-style view |
| Move index finger | Change the viewing angle |
| D | Return to drawing mode |
| C | Clear the drawing |
| Q | Quit |

## Tech stack

- Python 3.12
- OpenCV
- MediaPipe
- NumPy

## Installation and run

```
pip install -r requirements.txt
py -3.12 main.py
```

You need a working webcam and good lighting.

## Future improvements

- Generate real 3D meshes from drawn outlines
- Add gestures for scaling and moving objects
- Smoother shapes and a graphical interface
- Save and load drawings

## Author

Navami Prasanth, BCA (AI & DevOps) student
