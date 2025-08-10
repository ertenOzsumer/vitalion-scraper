import random, time

def human_sleep(a: float = 0.8, b: float = 1.8):
    """Sleep a small random time to mimic human pacing."""
    time.sleep(random.uniform(a, b))
