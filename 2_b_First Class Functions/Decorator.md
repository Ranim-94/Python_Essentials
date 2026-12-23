# Decorators in Python

## Table of Contents

- [Decorators in Python](#decorators-in-python)
  - [Table of Contents](#table-of-contents)
  - [1. The idea](#1-the-idea)
  - [2. Practical demo: timing `compute_fft` with tracing](#2-practical-demo-timing-compute_fft-with-tracing)
  - [3. Flow of execution](#3-flow-of-execution)
    - [Phase 1: definition time (before any call)](#phase-1-definition-time-before-any-call)
    - [Phase 2: call time (every call)](#phase-2-call-time-every-call)
    - [Why `func` is still available: closure](#why-func-is-still-available-closure)
    - [`*args, **kwargs`](#args-kwargs)
    - [`functools.wraps`](#functoolswraps)
  - [4. Must the wrapper call the original function?](#4-must-the-wrapper-call-the-original-function)
    - [Skipping it: caching (`functools.lru_cache`)](#skipping-it-caching-functoolslru_cache)
    - [Calling it several times: decorator with a parameter](#calling-it-several-times-decorator-with-a-parameter)
    - [No wrapper: registering](#no-wrapper-registering)

---

## 1. The idea

A decorator is a function that:
- takes a function as argument,
- adds some behavior **without changing the function's source code**,
- returns another function (usually an inner `wrapper`).

The `@` syntax is only a shortcut (see [`3_0_Decorators.py`](3_0_Decorators.py)):

```python
@decorator_function
def display():
    print('display function ran')

# exactly the same as:
display = decorator_function(display)
```

> `@something` above a `def` means: pass this function to `something`, and keep what
> comes back under the **same name**.

---

## 2. Practical demo: timing `compute_fft` with tracing

The prints `[1]` … `[6]` show **when** each part runs.

```python
import time
import numpy as np

def timed(func):
    print(f"[1] timed() runs, receives: {func.__name__}")
    def wrapper(*args, **kwargs):
        print(f"[3] wrapper runs, args = {args}")
        t0 = time.perf_counter()
        result = func(*args, **kwargs)          # <- the ORIGINAL compute_fft runs here
        print("[5] back in wrapper, original returned")
        print(f"    {func.__name__} took {1e3*(time.perf_counter()-t0):.3f} ms")
        return result
    print("[2] timed() returns wrapper (not executed yet)")
    return wrapper

@timed
def compute_fft(x):
    print("[4] original compute_fft body runs")
    return np.fft.fft(x)

print("---- module loaded, now calling ----")
X = compute_fft(np.ones(4))
print("[6] caller got:", X)
print("---- second call ----")
X = compute_fft(np.arange(4.0))
print("compute_fft is now:", compute_fft.__name__)
```

Output:

```
[1] timed() runs, receives: compute_fft
[2] timed() returns wrapper (not executed yet)
---- module loaded, now calling ----
[3] wrapper runs, args = (array([1., 1., 1., 1.]),)
[4] original compute_fft body runs
[5] back in wrapper, original returned
    compute_fft took 2.254 ms
[6] caller got: [4.+0.j 0.+0.j 0.+0.j 0.+0.j]
---- second call ----
[3] wrapper runs, args = (array([0., 1., 2., 3.]),)
[4] original compute_fft body runs
[5] back in wrapper, original returned
    compute_fft took 0.019 ms
compute_fft is now: wrapper
```

What to notice:
- `[1]` and `[2]` are printed **before** `---- module loaded, now calling ----`:
  `timed` runs when Python reads `@timed`, not when the function is called.
- `timed` runs **only once**. Each call only prints `[3] [4] [5]`.
- The last line shows that the name `compute_fft` now refers to `wrapper`.
- The 1st call (2.25 ms) is slower than the 2nd (0.019 ms) because of NumPy's one-time
  warm-up, not because of the decorator. For real timing, repeat and ignore the first run.

> [!IMPORTANT]
> A normal wrapper **only adds behavior**, and calls `func` and returns its result.


---

## 3. Flow of execution

### Phase 1: definition time (before any call)

When Python reads:

```python
@timed
def compute_fft(x): ...
```

it does:
1. creates the original function `compute_fft`;
2. calls `timed(compute_fft)`: inside `timed`, `func` = the original function → `[1]`;
3. `timed` creates `wrapper` (without executing it) and returns it → `[2]`;
4. stores the result under the name `compute_fft`:

```python
compute_fft = timed(compute_fft)   # the name now points to wrapper
```

`timed` has finished its job and never runs again.

### Phase 2: call time (every call)

```
caller: compute_fft(x)
   │      (the name now means wrapper)
   ▼
wrapper(x)                           [3]
   ├─ t0 = start time
   ├─ result = func(x)  ──────────►  original compute_fft(x)   [4]
   │                    ◄──────────  returns np.fft.fft(x)
   ├─ print elapsed time             [5]
   └─ return result
   │
   ▼
caller receives the FFT              [6]
```

`result = func(*args, **kwargs)` is the line that executes the **original**
`compute_fft`, i.e. the actual FFT.

### Why `func` is still available: closure

`timed` has already returned, yet `wrapper` can still use `func`. This is a **closure**
(see [`2_Closures.py`](2_Closures.py)): an inner function remembers the variables of the
function that created it. `wrapper` keeps a hidden reference to the original
`compute_fft` under the name `func`.

### `*args, **kwargs`

`wrapper` does not know which arguments the original function needs:
- `*args` collects positional arguments into a **tuple** → `args = (array(...),)`
- `**kwargs` collects keyword arguments into a **dict**
- `func(*args, **kwargs)` unpacks them and passes them on unchanged.

So the same `timed` works on any function, whatever its signature.

### `functools.wraps`

Because the name now points to `wrapper`, the function loses its own name and docstring
(`compute_fft.__name__` → `'wrapper'`). Standard fix:

```python
import functools

def timed(func):
    @functools.wraps(func)      # copy name, docstring, ... from func onto wrapper
    def wrapper(*args, **kwargs):
        ...
    return wrapper
```

Now `compute_fft.__name__` → `'compute_fft'`.

---

## 4. Must the wrapper call the original function?

**No.** If the wrapper does not call `func`, the original code **never runs**, and the
caller gets whatever `wrapper` returns (`None` if there is no `return`):

```python
def timed(func):
    def wrapper(*args, **kwargs):
        t0 = time.perf_counter()
        # result = func(*args, **kwargs)   <- removed
        print(f"took {1e3*(time.perf_counter()-t0):.3f} ms")
    return wrapper

@timed
def compute_fft(x):
    return np.fft.fft(x)

X = compute_fft(np.ones(4))   # prints "took 0.001 ms"
print(X)                      # None -> no FFT computed, and no error raised!
```

A decorator **replaces** the function with what it returns. Calling `func` inside the
wrapper is what keeps the original behavior. The wrapper is in control: it decides
**whether, when and how many times** the original runs.

| What the wrapper does with `func` | Typical use |
|---|---|
| calls it once, adds code before/after | timing, logging, input checks (`@timed`) |
| **sometimes skips it** | caching, permission checks |
| **calls it several times** | retry after an error, repeating a measurement |
| **no wrapper**: returns `func` itself | registering functions in a list/dict |

### Skipping it: caching (`functools.lru_cache`)

If the arguments were seen before, the saved result is returned and the function is
**not** called:

```python
from functools import lru_cache
from scipy.signal import get_window

@lru_cache
def window(name, N):
    print("computing window...")      # only printed when func really runs
    return get_window(name, N)

window("hann", 1024)   # computing window...   (func called)
window("hann", 1024)   # nothing printed       (func skipped, cached result)
```

Arguments must be hashable (strings, numbers, tuples). NumPy arrays don't work here.

### Calling it several times: decorator with a parameter

```python
def repeat(n):                 # extra level: receives the parameter
    def decorator(func):       # the real decorator
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)   # original runs n times
            return result
        return wrapper
    return decorator

@repeat(10)                    # = compute_fft = repeat(10)(compute_fft)
def compute_fft(x): ...
```

### No wrapper: registering

```python
signals = {}

def register(func):
    signals[func.__name__] = func
    return func                # the original itself, unchanged

@register
def sinc(t, B): ...

# signals == {'sinc': <function sinc>}
```
