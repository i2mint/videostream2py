"""Video capture as a ``stream2py`` source.

:class:`VideoCapture` wraps OpenCV's ``cv2.VideoCapture`` in the ``stream2py``
:class:`~stream2py.SourceReader` protocol, so a video file or a camera device
can be consumed like any other ``stream2py`` source. Each read yields a
``(timestamp, ret, frame)`` triple, keyed on the timestamp, or ``None`` when OpenCV has
no frame to give. Iterating over a file ends with the file; a ``StreamBuffer`` over it
gives all its frames, and then waits for more until it is stopped.
"""

import time
from typing import Any

import cv2
import operator

from stream2py import SourceReader
from stream2py.utility.typing_hints import ComparableType

_ITEMGETTER_0 = operator.itemgetter(0)

# A camera that misses a frame has another one soon.
_SLEEP_TIME_ON_READ_NONE_S = 0.01


class VideoCapture(SourceReader):
    """Video Capture using OpenCV"""

    def __init__(self, video_input: str | int = 0):
        """
        https://docs.opencv.org/4.2.0/d8/dfe/classcv_1_1VideoCapture.html#ac4107fb146a762454a8a87715d9b7c96
        https://docs.opencv.org/4.2.0/d8/dfe/classcv_1_1VideoCapture.html#aabce0d83aa0da9af802455e8cf5fd181

        :param video_input: filename or device id, see cv2.VideoCapture documentation for more info
        """
        if isinstance(video_input, str):
            self.is_file = True
        elif isinstance(video_input, int):
            self.is_file = False
        else:
            raise TypeError(
                f"{self.__class__.__name__} video_input must be type str or int: {type(video_input)}"
            )
        self.video_capture = None
        self._bt = -1
        self._last_timestamp = -1
        self.video_input = video_input

    @classmethod
    def video_input_info(cls, video_input: str | int) -> dict:
        """
        https://docs.opencv.org/4.2.0/d4/d15/group__videoio__flags__base.html#gaeb8dd9c89c10a5c63c139bf7c4f5704d

        :param video_input: filename or device id, see cv2.VideoCapture documentation for more info
        :return: dict

        .. todo:: filter for useful info
        """
        vid_cap = cv2.VideoCapture(video_input)
        try:
            return {
                cap_prop: vid_cap.get(getattr(cv2, cap_prop))
                for cap_prop in dir(cv2)
                if cap_prop.startswith("CAP_PROP_")
            }
        finally:
            vid_cap.release()  # or the device stays taken

    def open(self) -> None:
        self._bt = self.get_timestamp()
        self.video_capture = cv2.VideoCapture(self.video_input)
        if self.is_opened() is False:
            raise OSError(
                f"{self.__class__.__name__} error opening video stream or file: {self.video_input}"
            )

    def read(self) -> Any | None:
        """The next frame.

        :return: (timestamp, ret, frame), or None when there is no frame: a file has
            ended, or a camera has none at the moment
        """
        ret, frame = self.video_capture.read()
        if not ret:
            return None
        # The timestamp is the key, so no two frames may have the same: a file can be read
        # faster than the clock ticks (on Windows above all), and a clock can be set back
        self._last_timestamp = max(self.get_timestamp(), self._last_timestamp + 1)
        return self._last_timestamp, ret, frame

    def __iter__(self):
        """Iterate over the frames: of a file, to its end; of a camera, until it is closed.

        OpenCV does not say why it has no frame. So any ``str`` input (a file, but also a
        URL or a device path) ends at the first frame that is missing or damaged. Call
        ``read`` to go on past one.
        """
        while True:
            data = self.read()
            if data is not None:
                yield data
            elif self.is_file or not self.is_opened():
                return
            else:
                time.sleep(self._sleep_time_on_iter_none_s)

    @property
    def sleep_time_on_read_none_s(self) -> float:
        return _SLEEP_TIME_ON_READ_NONE_S

    def close(self) -> None:
        self.video_capture.release()

    @property
    def info(self) -> dict:
        _info = {"video_input": self.video_input, "bt": self._bt}
        if self.is_opened():
            _info.update(
                frame_width=int(self.video_capture.get(cv2.CAP_PROP_FRAME_WIDTH)),
                frame_height=int(self.video_capture.get(cv2.CAP_PROP_FRAME_HEIGHT)),
                fps=self.video_capture.get(cv2.CAP_PROP_FPS),
            )
        return _info

    def key(self, data) -> ComparableType:
        """
        :param data: (timestamp, ret, frame)
        :return: timestamp
        """
        return _ITEMGETTER_0(data)

    def is_opened(self) -> bool:
        return self.video_capture is not None and self.video_capture.isOpened()


if __name__ == "__main__":
    video_input = 0
    from pprint import pprint

    pprint(VideoCapture.video_input_info(video_input))

    print("starting recording")
    with VideoCapture(video_input=video_input) as cap:
        print(cap.info)
        print("Press 'q' to quit")
        while cap.is_opened():
            data = cap.read()
            if data is not None:
                ts, ret, frame = data
                cv2.imshow("frame", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
