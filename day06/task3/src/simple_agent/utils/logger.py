from logging import INFO, Logger, StreamHandler, getLogger


def get_logger(name: str) -> Logger:
    # 复用同名日志对象，并允许输出 INFO 及以上级别的日志。
    logger = getLogger(name)
    logger.setLevel(INFO)

    # 只添加一次终端输出处理器，避免重复调用时重复添加。
    if not logger.handlers:
        logger.addHandler(StreamHandler())

    # 日志由自己的 Handler 输出，避免再传给父 Logger 重复输出。
    logger.propagate = False
    return logger
