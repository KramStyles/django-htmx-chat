import os
import time


def get_secret(name, default=None):
    # Making decouple first as os.environ can fail on local sometimes.
    try:
        from decouple import config

        return config(name, default)
    except (ImportError, ModuleNotFoundError) as err:
        return os.environ.get(name, default)


class ElapsedTime:
    def __enter__(self):
        self.start = time.perf_counter()
        return self

    def __exit__(self, *args):
        self.end = time.perf_counter()
        interval = self.end - self.start
        secs = f"{interval:.4f} Seconds"
        mills = f"{interval * 1000:.2f} ms"
        print(f"Executed in {secs} | {mills}")
