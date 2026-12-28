import time  # for simulating computing time
from proglog import default_bar_logger
from proglog import ProgressBarLogger
from proglog import TqdmProgressBarLogger


def my_routine(iterations=10, logger="bar"):
    """Run several loops to showcase Proglog."""
    logger = default_bar_logger(logger)  # shorthand to generate a bar logger
    for i in logger.iter_bar(iteration=range(iterations)):
        for j in logger.iter_bar(animal=["dog", "cat", "rat", "duck"]):
            time.sleep(0.02)  # simulate some computing time


def test_basic_log():
    my_routine()


def test_tqdm_log():
    logger = TqdmProgressBarLogger(ignored_bars=("animal",), min_time_interval=1.0)
    my_routine(logger=logger)


def test_iter_bar_with_unsized_frames():
    logger = ProgressBarLogger(min_time_interval=60)
    # A stream can follow a known-length clip under the same bar name.
    assert list(logger.iter_bar(frame=["old"])) == ["old"]
    frames = (frame for frame in ["first", "second"])
    stream = logger.iter_bar(frame=frames)
    assert next(stream) == "first"
    assert logger.bars["frame"]["total"] is None
    assert list(stream) == ["second"]
    assert logger.bars["frame"]["index"] == 2
    assert logger.bars["frame"]["total"] == 2


def test_iter_bar_with_new_unsized_bar():
    logger = ProgressBarLogger()
    assert list(logger.iter_bar(frame=iter([1, 2]))) == [1, 2]
    assert logger.bars["frame"]["index"] == 2


def test_empty_iter_bar_reports_no_completed_items():
    for frames in [[], iter(())]:
        logger = ProgressBarLogger()
        assert list(logger.iter_bar(frame=frames)) == []
        assert logger.bars["frame"]["total"] == 0
        assert logger.bars["frame"]["index"] == 0


def test_tqdm_closes_completed_stream_and_empty_bar():
    logger = TqdmProgressBarLogger(notebook=False)
    for frames in [iter([1, 2]), iter(()), [3, 4], []]:
        list(logger.iter_bar(frame=frames))
        assert logger.tqdm_bars["frame"] is None
