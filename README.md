
# videostream2py
stream2py interface to video


To install:	```pip install videostream2py```

```python
from videostream2py import VideoCapture

with VideoCapture("video.mp4") as source:  # or the number of a camera, such as 0
    for timestamp, ret, frame in source:
        ...
```

`read()` gives one `(timestamp, ret, frame)` at a time, or `None` when there is no frame: the file has ended, or the camera has none at the moment.

A `StreamBuffer` does not know that a file has ended: it gives the frames and then waits for more, until you stop it. It keeps the last `maxlen` frames only: when they come faster than you take them, the oldest are dropped. To read every frame of a file, iterate over the source itself, as above.
