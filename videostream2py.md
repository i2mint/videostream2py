> built 2026-12-24 10:11 UTC from 93785f3 (master) · videostream2py 0.0.4. Details: build_info.json

# index.html.md

# videostream2py

stream2py interface to video

To install:	`pip install videostream2py`

```python
from videostream2py import VideoCapture

with VideoCapture("video.mp4") as source:  # or the number of a camera, such as 0
    for timestamp, ret, frame in source:
        ...
```

`read()` gives one `(timestamp, ret, frame)` at a time, or `None` when there is no frame: the file has ended, or the camera has none at the moment.

A `StreamBuffer` does not know that a file has ended: it gives the frames and then waits for more, until you stop it. It keeps the last `maxlen` frames only: when they come faster than you take them, the oldest are dropped. To read every frame of a file, iterate over the source itself, as above.


# api.html.md

# API reference

| [`videostream2py`](_autosummary/videostream2py.html.md#module-videostream2py)   | stream2py interface to video.   |
|-----------------------------------------------------------------------------------------|---------------------------------|


# _autosummary/videostream2py.html.md

# videostream2py

stream2py interface to video.

Read frames from a video file or a camera device as a `stream2py` source.

The package’s entry point is [`VideoCapture`](_autosummary/videostream2py.video.html.md#videostream2py.video.VideoCapture), a
`stream2py.SourceReader` backed by OpenCV’s `cv2.VideoCapture`:

```pycon
>>> from videostream2py import VideoCapture
>>> VideoCapture.__name__
'VideoCapture'
>>> with VideoCapture(video_input="video.mp4") as cap:
...     for timestamp, ret, frame in cap:
...         ...
```

The re-export is lazy (PEP 562): a plain `import videostream2py` never imports
OpenCV. Anything that actually materialises an exported name does – not only
`from videostream2py import VideoCapture` but also `import *`, `hasattr`,
[`inspect.getmembers()`](https://docs.python.org/3/library/inspect.html#inspect.getmembers) and [`help()`](https://docs.python.org/3/builtins/functions.html#help). So on a host where `import cv2`
itself fails – Linux without `libGL.so.1` – importing this package still
works, while introspecting it raises that `ImportError`.

### Classes

| [`VideoCapture`](_autosummary/videostream2py.html.md#videostream2py.VideoCapture)([video_input])   | Video Capture using OpenCV   |
|--------------------------------------------------------------------------------|------------------------------|

### *class* videostream2py.VideoCapture(video_input=0)

Bases: `SourceReader`

Video Capture using OpenCV

#### close()

Close and clean up source reader.
Will be called when StreamBuffer stops or if an exception is raised during read and append
loop.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### *property* info *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)*

A dict with important source info. Default can be init_kwargs and open timestamp.

This info will be available in BufferReader after SourceReader has opened but any changes
made between open and close are not guaranteed to be visible. Any continuous status updates
should be included with read data instead.

* **Returns:**
  dict

#### key(data)

* **Parameters:**
  **data** – (timestamp, ret, frame)
* **Return type:**
  `ComparableType`
* **Returns:**
  timestamp

#### open()

Set up source to be read and set some source info affected by open time like the time of
open. Will be called in StreamBuffer immediately before first read.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### read()

The next frame.

* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any) | [`None`](https://docs.python.org/3/builtins/constants.html#None)
* **Returns:**
  (timestamp, ret, frame), or None when there is no frame: a file has
  ended, or a camera has none at the moment

#### *property* sleep_time_on_read_none_s *: [float](https://docs.python.org/3/builtins/functions.html#float)*

Sets default sleep time for StreamBuffer when it reads None from SourceReader.
Useful when you know the period between data points.

For example if data only comes once every 10 seconds,
it would be inefficient to try and read again every 0.1 seconds and get None up to 100 times
but every 10 seconds or even 1 second would be much more reasonable depending on the use
case. Not necessary if read is a blocking function that always returns a data point.

Default is None which delegates the sleep time to StreamBuffer’s default.

* **Returns:**
  Optional[Union[int, float]] number of seconds to sleep

#### *classmethod* video_input_info(video_input)

[https://docs.opencv.org/4.2.0/d4/d15/group_\_videoio_\_flags_\_base.html#gaeb8dd9c89c10a5c63c139bf7c4f5704d](https://docs.opencv.org/4.2.0/d4/d15/group__videoio__flags__base.html#gaeb8dd9c89c10a5c63c139bf7c4f5704d)

* **Parameters:**
  **video_input** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`int`](https://docs.python.org/3/builtins/functions.html#int)) – filename or device id, see cv2.VideoCapture documentation for more info
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  dict

### Modules

| [`video`](_autosummary/videostream2py.video.html.md#module-videostream2py.video)   | Video capture as a `stream2py` source.   |
|--------------------------------------------------------------------------------------|------------------------------------------|


# _autosummary/videostream2py.video.html.md

# videostream2py.video

Video capture as a `stream2py` source.

[`VideoCapture`](_autosummary/videostream2py.video.html.md#videostream2py.video.VideoCapture) wraps OpenCV’s `cv2.VideoCapture` in the `stream2py`
`SourceReader` protocol, so a video file or a camera device
can be consumed like any other `stream2py` source. Each read yields a
`(timestamp, ret, frame)` triple, keyed on the timestamp, or `None` when OpenCV has
no frame to give. Iterating over a file ends with the file; a `StreamBuffer` over it
gives the frames, and then waits for more until it is stopped.

### Classes

| [`VideoCapture`](_autosummary/videostream2py.video.html.md#videostream2py.video.VideoCapture)([video_input])   | Video Capture using OpenCV   |
|--------------------------------------------------------------------------------|------------------------------|

### *class* videostream2py.video.VideoCapture(video_input=0)

Bases: `SourceReader`

Video Capture using OpenCV

#### close()

Close and clean up source reader.
Will be called when StreamBuffer stops or if an exception is raised during read and append
loop.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### *property* info *: [dict](https://docs.python.org/3/builtins/stdtypes.html#dict)*

A dict with important source info. Default can be init_kwargs and open timestamp.

This info will be available in BufferReader after SourceReader has opened but any changes
made between open and close are not guaranteed to be visible. Any continuous status updates
should be included with read data instead.

* **Returns:**
  dict

#### key(data)

* **Parameters:**
  **data** – (timestamp, ret, frame)
* **Return type:**
  `ComparableType`
* **Returns:**
  timestamp

#### open()

Set up source to be read and set some source info affected by open time like the time of
open. Will be called in StreamBuffer immediately before first read.

* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None)

#### read()

The next frame.

* **Return type:**
  [`Any`](https://docs.python.org/3/library/typing.html#typing.Any) | [`None`](https://docs.python.org/3/builtins/constants.html#None)
* **Returns:**
  (timestamp, ret, frame), or None when there is no frame: a file has
  ended, or a camera has none at the moment

#### *property* sleep_time_on_read_none_s *: [float](https://docs.python.org/3/builtins/functions.html#float)*

Sets default sleep time for StreamBuffer when it reads None from SourceReader.
Useful when you know the period between data points.

For example if data only comes once every 10 seconds,
it would be inefficient to try and read again every 0.1 seconds and get None up to 100 times
but every 10 seconds or even 1 second would be much more reasonable depending on the use
case. Not necessary if read is a blocking function that always returns a data point.

Default is None which delegates the sleep time to StreamBuffer’s default.

* **Returns:**
  Optional[Union[int, float]] number of seconds to sleep

#### *classmethod* video_input_info(video_input)

[https://docs.opencv.org/4.2.0/d4/d15/group_\_videoio_\_flags_\_base.html#gaeb8dd9c89c10a5c63c139bf7c4f5704d](https://docs.opencv.org/4.2.0/d4/d15/group__videoio__flags__base.html#gaeb8dd9c89c10a5c63c139bf7c4f5704d)

* **Parameters:**
  **video_input** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`int`](https://docs.python.org/3/builtins/functions.html#int)) – filename or device id, see cv2.VideoCapture documentation for more info
* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)
* **Returns:**
  dict


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-24 10:11 UTC** from commit 93785f3 on branch master, for **videostream2py 0.0.4** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.4) is behind the latest release on PyPI (0.0.5): `pip install videostream2py` gives newer code than these docs describe.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 93785f3bcf36acb976f484ad7e33245150a0ca8e |
| Branch              | master                                   |
| Tags at this commit | none                                     |
| Working tree        | clean                                    |
| Remote              | https://github.com/i2mint/videostream2py |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | i2mint/videostream2py                                                         |
| Run          | 51562707086                                                                   |
| Ref          | refs/heads/master                                                             |
| Event commit | 93785f3bcf36acb976f484ad7e33245150a0ca8e (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                         |
|---------------|-----------------------------------------|
| theme         | auto (Sphinx theme sphinxawesome_theme) |
| accent        | #006096                                 |
| api_generator | autosummary                             |
| ignore        | tests/, scrap/, examples/               |
| agent_outputs | true                                    |
| aggregates    | md                                      |
| ai_artifacts  | true                                    |

## Package on PyPI

Latest release: 0.0.5, newer than the documented version (0.0.4).

## Reproduce

```bash
git clone https://github.com/i2mint/videostream2py && cd videostream2py
git checkout 93785f3bcf36acb976f484ad7e33245150a0ca8e
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/
```

The same data, for machines: build_info.json (schema version 1).


