"""Tests for :class:`~videostream2py.video.VideoCapture`: a tiny file, and a pretended camera."""

import itertools

import numpy as np
import pytest

from videostream2py import video
from videostream2py.video import VideoCapture

N_FRAMES = 5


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
    """Gives a frame, then none, then a frame, then none for ever."""

    instances = []

    def __init__(self, video_input):
        self.answers = iter([(True, "a"), (False, None), (True, "b")])
        self.is_released = False
        self.instances.append(self)

    def read(self):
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
