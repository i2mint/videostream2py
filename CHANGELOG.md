# Changelog

## 0.0.5

- `VideoCapture.read()` returns `None` when OpenCV has no frame. Before, it returned `(timestamp, False, None)`, without end after the last frame of a file. Code that tested the second item must now test for `None`.
- Iterating over a `VideoCapture` of a file ends with the file. So does iterating over any other `str` input (a URL, a device path) at the first frame that is missing or damaged; call `read()` to go on past one.
- A `StreamBuffer` over a file gives a frame once, and then waits for more until it is stopped (as ever, it drops the oldest frames beyond its `maxlen`). Before, it filled up with `(timestamp, False, None)` items, so a loop over it that stopped at the first of those must now stop in another way.
- A `StreamBuffer` tries again 0.01 s after a missing frame.
- Every frame has a later timestamp than the one before. Two frames of a file could have the same, which ended a `StreamBuffer` over it with an error.
- `VideoCapture.video_input_info` lets go of the camera or file when it is done.
