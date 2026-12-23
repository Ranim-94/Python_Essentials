


def fib(n:int) -> int:
    a, b = 0, 1
    for i in range(n):
        a, b = b, a+b
    return a


def compute_square(args: float) -> float:
    """Return the square of some nb."""
    return args.nb**2


def compute_cube(args: float) -> float:
    """Return the square of some nb."""
    return args.nb**3


def add(a, b):
    return a + b

def sub(a, b):
    return a - b

def mul(a, b):
    return a * b

def div(a, b):
    return a / b