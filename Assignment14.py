import logging

log = logging.getLogger("my_app")
log.setLevel(logging.DEBUG)

fmt = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

f1 = logging.FileHandler("test.log")
f1.setFormatter(fmt)

c1 = logging.StreamHandler()
c1.setFormatter(fmt)

log.addHandler(f1)
log.addHandler(c1)

log.debug("debugging value x = 10")
log.info("program started")
log.warning("low disk space warning")
log.error("file not found error")
log.critical("system crash")