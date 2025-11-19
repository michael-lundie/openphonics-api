import logging
import sys
from loguru import logger as loguru_logger

class InterceptHandler(logging.Handler):
    def emit(self, record):
        try:
            level = loguru_logger.level(record.levelname).name
        except ValueError:
            level = record.levelno

        frame, depth = logging.currentframe(), 2
        while frame and frame.f_code.co_filename == logging.__file__:
            frame = frame.f_back
            depth += 1

        loguru_logger.bind(
            request_id=getattr(record, 'request_id', None),
            method=getattr(record, 'method', None)
        ).opt(
            depth=depth,
            exception=record.exc_info
        ).log(level, record.getMessage())


def create_logger():
    # Remove existing sinks
    loguru_logger.remove()

    def safe_format(record):
        # prevent KeyError by ensure key existance
        record["extra"]["request_id"] = record["extra"].get("request_id", "-")
        record["extra"]["method"] = record["extra"].get("method", "-")
        return (
            "<green>{time:YYYY-MM-DD HH:mm:ss.SSS}</green> | "
            "<level>{level: <8}</level> | "
            "request_id={extra[request_id]} | "
            "method={extra[method]} | "
            "<cyan>{name}</cyan>:<cyan>{function}</cyan> - <level>{message}</level>\n"
        )

    loguru_logger.add(
        sys.stdout,
        enqueue=False,
        backtrace=True,
        level="DEBUG",
        format=safe_format
    )

    loguru_logger.add("debug.log", level="DEBUG", rotation="1 MB", format=safe_format)

    # Use InterceptHandler for stdlib loggers
    logging.basicConfig(handlers=[InterceptHandler()], level=0, force=True)
    for _log in ['uvicorn', 'uvicorn.error', 'uvicorn.access', 'fastapi']:
        _logger = logging.getLogger(_log)
        _logger.handlers = [InterceptHandler()]
        _logger.propagate = False

    return loguru_logger.bind(request_id=None, method=None)


_bound_logger = create_logger()
logger = _bound_logger
