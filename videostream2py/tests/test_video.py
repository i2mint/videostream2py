"""Tests for :class:`~videostream2py.video.VideoCapture`: a tiny file, and a pretended camera."""

import itertools
import time

import numpy as np
import pytest

from videostream2py import video
from videostream2py.video import VideoCapture

N_FRAMES = 5
PATIENCE_S = 10  # for a loaded machine; nothing waits this long when all is well


def wait_until(condition):
    deadline = time.monotonic() + PATIENCE_S
    while not condition():
        assert time.monotonic() < deadline, "waited too long"
        time.sleep(0.005)


@pytest.fixture
def video_file(tmp_path):
    path = str(tmp_path / "tiny.avi")
    fourcc = video.cv2.VideoWriter_fourcc(*"MJPG")
    writer = video.cv2.VideoWriter(path, fourcc, 10, (32, 24))
    assert writer.isOpened()
    for i in range(N_FRAMES):
        writer.write(np.full((24, 32, 3), 40 * i, dtype=np.uint8))
    writer.release()
    return path


class PretendedCamera:
    """Gives a frame, then none, then a frame, then none; and none once released."""

    instances = []

    def __init__(self, video_input):
        self.answers = iter([(True, "a"), (False, None), (True, "b")])
        self.n_reads = 0
        self.is_released = False
        self.instances.append(self)

    def read(self):
        self.n_reads += 1
        assert self.n_reads < 100, "read again and again without end"
        if self.is_released:
            return False, None
        return next(self.answers, (False, None))

    def get(self, prop):
        return 0.0

    def isOpened(self):
        return not self.is_released

    def release(self):
        self.is_released = True


@pytest.fixture
def camera(monkeypatch):
    monkeypatch.setattr(PretendedCamera, "instances", [])
    monkeypatch.setattr(video.cv2, "VideoCapture", PretendedCamera)
    return PretendedCamera


def test_iterating_over_a_file_ends_with_the_file(video_file):
    with VideoCapture(video_file) as source:
        # (islice: the source used to go on for ever)
        frames = list(itertools.islice(source, 3 * N_FRAMES))
    assert len(frames) == N_FRAMES
    for timestamp, ret, frame in frames:
        assert ret
        assert frame.shape == (24, 32, 3)


def test_read_gives_none_after_the_last_frame(video_file):
    with VideoCapture(video_file) as source:
        items = [source.read() for _ in range(N_FRAMES + 2)]
    assert [item is None for item in items] == [False] * N_FRAMES + [True] * 2


def test_iterating_over_a_camera_goes_on_after_a_missing_frame(camera):
    with VideoCapture(0) as source:
        frames = [frame for _, _, frame in itertools.islice(source, 2)]
    assert frames == ["a", "b"]


def test_video_input_info_releases_the_camera(camera):
    assert "CAP_PROP_FPS" in VideoCapture.video_input_info(0)
    (capture,) = camera.instances
    assert capture.is_released


def test_iterating_over_a_camera_ends_when_it_is_closed(camera):
    with VideoCapture(0) as source:
        frames = iter(source)
        assert next(frames)[2] == "a"
    assert list(itertools.islice(frames, 5)) == []


def test_a_buffer_gives_every_frame_of_a_file_once(video_file):
    with VideoCapture(video_file).stream_buffer(maxlen=3 * N_FRAMES) as buffer:
        wait_until(lambda: len(buffer.source_buffer) >= N_FRAMES)
        time.sleep(0.1)  # time enough for the items without a frame that used to follow
        items = buffer.mk_reader().range(0, float("inf"))
    assert [ret for _, ret, _ in items] == [True] * N_FRAMES


def test_no_two_frames_have_the_same_timestamp(video_file, monkeypatch):
    clock = iter([1000, 1001, 1001, 1001, 900, 2000])  # open, then one for each frame
    monkeypatch.setattr(VideoCapture, "get_timestamp", lambda *_: next(clock))
    with VideoCapture(video_file) as source:
        assert [timestamp for timestamp, _, _ in source] == [1001, 1002, 1003, 1004, 2000]
