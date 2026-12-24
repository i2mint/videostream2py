# videostream2py.video

Video capture as a `stream2py` source.

[`VideoCapture`](#videostream2py.video.VideoCapture) wraps OpenCV’s `cv2.VideoCapture` in the `stream2py`
`SourceReader` protocol, so a video file or a camera device
can be consumed like any other `stream2py` source. Each read yields a
`(timestamp, ret, frame)` triple, keyed on the timestamp, or `None` when OpenCV has
no frame to give. Iterating over a file ends with the file; a `StreamBuffer` over it
gives the frames, and then waits for more until it is stopped.

### Classes

| [`VideoCapture`](#videostream2py.video.VideoCapture)([video_input])   | Video Capture using OpenCV   |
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
