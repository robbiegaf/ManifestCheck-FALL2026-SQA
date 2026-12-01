"""Opt-in forensic call records for the SQA targets."""

import logging
from functools import wraps
from itertools import count


logger = logging.getLogger("slikube.forensics")
event_ids = count(1)


def record_call(function):
    """Record call outcomes without logging arguments or return values."""
    method = f"{function.__module__}.{function.__qualname__}"

    @wraps(function)
    def wrapped(*args, **kwargs):
        if not logger.isEnabledFor(logging.INFO):
            return function(*args, **kwargs)

        event_id = next(event_ids)
        logger.info("call=%d method=%s event=start", event_id, method)
        try:
            result = function(*args, **kwargs)
        except Exception as error:
            logger.info(
                "call=%d method=%s event=error exception=%s",
                event_id, method, type(error).__name__,
            )
            raise
        logger.info(
            "call=%d method=%s event=return result_type=%s",
            event_id, method, type(result).__name__,
        )
        return result

    return wrapped
