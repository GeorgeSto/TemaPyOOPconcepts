from concurrent.futures import ThreadPoolExecutor

# executa mai multe operatii in paralel, maxim 5 thread-uri
executor = ThreadPoolExecutor(max_workers=5)

def run_in_thread(func, *args, **kwargs):
    return executor.submit(func, *args, **kwargs)
