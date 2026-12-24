# Changelog

## 0.0.5

- `VideoCapture.read()` returns `None` when OpenCV has no frame. Before, it returned `(timestamp, False, None)`, without end after the last frame of a file. Code that tested the second item must now test for `None`.
- Iterating over a `VideoCapture` of a file ends with the file.
- `VideoCapture.video_input_info` lets go of the camera or file when it is done.
