# OOP Part 2: dataclass and attribute handling

## Table of contents

- [OOP Part 2: dataclass and attribute handling](#oop-part-2-dataclass-and-attribute-handling)
  - [Table of contents](#table-of-contents)
  - [1. Prerequisites](#1-prerequisites)
  - [2. Files of this demo](#2-files-of-this-demo)
  - [3. What an object contains](#3-what-an-object-contains)
  - [4. Advantage of `@dataclass`](#4-advantage-of-dataclass)
    - [Write each name once instead of 3 times](#write-each-name-once-instead-of-3-times)
    - [Table of comparison](#table-of-comparison)
    - [Which lines become fields?](#which-lines-become-fields)
    - [Reading a result declaration](#reading-a-result-declaration)
  - [5. Design principle: variable/attribute handling](#5-design-principle-variableattribute-handling)
    - [Method A: local variable](#method-a-local-variable)
    - [Method B: attribute created inside a method](#method-b-attribute-created-inside-a-method)
    - [Method C: declared at the top, filled later](#method-c-declared-at-the-top-filled-later)
    - [Why C is better than B](#why-c-is-better-than-b)
    - [How to choose](#how-to-choose)
  - [6 @property decorator](#6-property-decorator)
    - [Definition](#definition)
    - [Three ways to write `fs`](#three-ways-to-write-fs)
    - [Benefit 1: `fs` follows the inputs](#benefit-1-fs-follows-the-inputs)
    - [Benefit 2: protection against a wrong assignment](#benefit-2-protection-against-a-wrong-assignment)
    - [Trade-off: what `@property` does not do](#trade-off-what-property-does-not-do)
    - [Property or method?](#property-or-method)
  - [7. Summary](#7-summary)

---

## 1. Prerequisites

- Folder [`2_b_First Class Functions`](../2_b_First%20Class%20Functions/)
- Review [`Decorator.md`](../2_b_First%20Class%20Functions/Decorator.md) first: `@dataclass` is a
  decorator applied to a **class** instead of a function.

---

## 2. Files of this demo

| File | Content |
|---|---|
| [`Signal_Sim.py`](Signal_Sim.py) | the class `SignalSim`: `generate_signal()` and `plot_time_signal()` |
| [`main_signal.py`](main_signal.py) | entry point: `python main_signal.py` |

`SignalSim` is the time-domain part of `SpectrumSim` (`spectrum_sim.py`, in the DSP repo). It is
kept small because the goal here is the class design, not the DSP.

---

## 3. What an object contains

What I learned before in OOP: I pass the inputs to the constructor, then I use them to generate
results. This is true, but there is a second part: **what does the object hold during its life?**

It holds the inputs **plus any results it stores**. These are its attributes, and together they
make up its **shape**.

| | Inputs | Results |
|---|---|---|
| Examples | `choice_signal`, `bandwidth_Hz`, `nb_samples` | `_time_axis`, `_sig_sampled` |
| When | when we **create** the object | when the object **works** |
| Passed to the constructor? | yes | no |
| Declared at the top of the class? | yes, with a default value | yes, as `None` |
| Who sets the value? | the user | the methods of the class |

```python
# main_signal.py
sim = SignalSim(choice_signal="sinc", bandwidth_Hz=30)   # creation: inputs only
sim.sig_sampled                                          # None -> not computed yet
sim.generate_signal()                                    # the object works
sim.sig_sampled                                          # array of samples
```

---

## 4. Advantage of `@dataclass`

### Write each name once instead of 3 times

In a classic class, each input is written **3 times** in `__init__`: in the signature, to the left of
`=` and to the right of `=`. With `@dataclass`, it is written **once**, and `__init__` is generated.

<table>
<tr>
<th>Classic class: you write everything</th>
<th><code>@dataclass</code>: generated for you</th>
</tr>
<tr>
<td valign="top">

```python
class SignalSim:
    def __init__(self,
                 choice_signal="sinc",
                 bandwidth_Hz=30.0,
                 nb_samples=800):
        self.choice_signal = choice_signal
        self.bandwidth_Hz = bandwidth_Hz
        self.nb_samples = nb_samples
        # Note for example: each attribute is repeated 3 times:
        # left, right and in init(self,....)
```

</td>
<td valign="top">

```python
@dataclass
class SignalSim:
    choice_signal: str = "sinc"
    bandwidth_Hz: float = 30.0
    nb_samples: int = 800

    # __init__ is generated
```

</td>
</tr>
</table>

The object is created in the same way in both cases, so `main_signal.py` does not change.

>[!IMPORTANT]
> When using @dataclass decorator, we must use **type hint** so can attribute interpreted as **field**, and these parameters can be pass correctly to the generate `__init__`

### Table of comparison

| | Classic `__init__` | `@dataclass` |
|---|---|---|
| Constructor | written by hand | generated from the fields |
| Add a new input | edit the signature **and** the body | add **one line** |
| `print(sim)` (`__repr__`) | `<__main__.SignalSim object at 0x7f...>` | `SignalSim(choice_signal='sinc', bandwidth_Hz=30.0, ...)` |
| `sim1 == sim2` (`__eq__`) | `True` only if it is the same object | compares the values of the fields |
| Validation | inside `__init__` | inside `__post_init__`, which runs right after `__init__` |
| Type hints | optional | required: they identify the fields |

`__repr__` is the text representation of the object: what Python shows for `print(sim)` or when we
type `sim` in the console.

### Which lines become fields?

The **type hint** makes the difference:

```python
@dataclass
class Demo:
    a: float = 1.0                  # type hint    -> field, constructor parameter
    b = 2.0                         # no type hint -> plain class attribute, ignored by dataclass
    C: ClassVar[tuple] = ("x",)     # ClassVar     -> class constant, not a field
```

Python does **not** check the type hints at run time: `Demo(a="hello")` gives no error. This is why
`SignalSim` checks its inputs in `__post_init__`.

### Reading a result declaration

```python
_time_axis: Optional[np.ndarray] = field(default=None, init=False, repr=False, compare=False)
```

| Part | Meaning |
|---|---|
| `_time_axis` | leading underscore: private by convention |
| `Optional[np.ndarray]` | type hint: a NumPy array **or** `None` |
| `default=None` | not computed yet |
| `init=False` | "this belongs to the object, but it isn't an input" |
| `repr=False` | not shown by `print(sim)`, otherwise it would show the whole array |
| `compare=False` | ignored by `==`, because comparing two arrays this way raises a `ValueError` |

Because of `init=False`, the user cannot pass a result:

```python
SignalSim(_time_axis=1)
# TypeError: SignalSim.__init__() got an unexpected keyword argument '_time_axis'
```

---

## 5. Design principle: variable/attribute handling

In this section we see some guidline how we handle variables during a simulation.
The goal is to organise our simulation the most of possible, so when dealing with large and bigger simulations, we have some guideiline how to organize our code, and **why** we are doing this.

`generate_signal()` computes an output called `time_axis`. There are three ways to handle this variable.

### Method A: local variable

```python
def generate_signal(self):
    time_axis = np.arange(-N / 2, N / 2) / self.fs     # no self: lost when the method ends
```

Good when **no other method** needs the value.

However, usually in scientific simulation, these variables are needed for other functions, like `plot_time_signal()`, so this variable (which is a result) is better to be declared as attribute in this case.

Even if we return it, like write `return time_axis`, we still then for other functions to modifiy the signature for all of them, so making it as attribute and feature the OOP benifits (grouping of variables inside `self`) it better.

To make `time_axis` an attribute, we have 2 methods, shown below.

### Method B: attribute created inside a method

```python
def generate_signal(self):
    self._time_axis = np.arange(-N / 2, N / 2) / self.fs     # first time we see _time_axis
```

It works in Python, but the attribute does not exist before `generate_signal()` is called.

### Method C: declared at the top, filled later

```python
@dataclass
class SignalSim:
    # ... inputs ...
    _time_axis: Optional[np.ndarray] = field(default=None, init=False, repr=False, compare=False)

    def generate_signal(self):
        self._time_axis = np.arange(-N / 2, N / 2) / self.fs
```

In a classic class, the equivalent is `self._time_axis = None` inside `__init__`.

### Why C is better than B

**1st argument: inputs and results are clearly separated**

The class shows which attributes come from the user, and which ones (`init=False`) are computed by
the object ([section 3](#3-what-an-object-contains)).

**2nd argument: we can check the order of the steps**

The order of the calls is not enforced, so the user may skip a step:

```python
sim = SpectrumSim()
sim.compute_spectrum()      # before generate_signal()
```

Since `_sig_sampled` is declared at the top, it already exists and its value is `None`. So
`compute_spectrum()` can check it:

```python
def compute_spectrum(self):
    if self._sig_sampled is None:
        raise RuntimeError("Call generate_signal() before compute_spectrum()")
    # ... from here, the signal exists ...
```

| | Error seen by the user |
|---|---|
| Method B | `AttributeError: 'SpectrumSim' object has no attribute '_sig_sampled'` (looks like a typo) |
| Method C with the check | `RuntimeError: Call generate_signal() before compute_spectrum()` (says what to do) |

Declaring the attribute makes the check easy, but **we still have to write it**. `SignalSim` does the
same check in `plot_time_signal()`, and `main_signal.py` shows the message.

**3rd argument: the shape of the object is known from the start**

With method B, we need to read every method and look for `self.something = ...` to know what the
object contains. With method C, we read the top of the class. Tools prefer it too: `pylint` reports
method B as `attribute-defined-outside-init`.

### How to choose

C is the best way **when the value must be stored**. The first question is whether to store it at all:

| Question | Choice | Example in `SignalSim` |
|---|---|---|
| Used only inside one method? | **A**: local variable | `time_cont`, `sig_cont` in `plot_time_signal()` |
| Needed later by another method? | **C**: declared at the top | `_time_axis`, `_sig_sampled` |
| Quick to compute from the inputs? | `@property`, nothing stored | `fs` |

`fs` is a `@property` so that it always follows the inputs: if `bandwidth_Hz` changes, the next read
of `sim.fs` gives the new value.

---

## 6 @property decorator

### Definition

`@property` lets us call a **method** as if it were an **attribute**: we write `sim.fs`, without `()`,
and Python runs the method behind it.

```python
# Signal_Sim.py
@property
def fs(self) -> float:
    return self.oversampling_factor * self.bandwidth_Hz

# main_signal.py
sim.fs          # 90: looks like an attribute, but the method runs
```

It is a decorator like the others: `@property` means `fs = property(fs)`. The name `fs` now refers to
a `property` object, and Python calls our function each time we read `sim.fs`.

### Three ways to write `fs`

<table>
<tr>
<th>1. Attribute in the constructor</th>
<th>2. Classical method</th>
<th>3. <code>@property</code></th>
</tr>
<tr>
<td valign="top">

```python
def __post_init__(self):
    self._validate()
    self.fs = (
        self.oversampling_factor
        * self.bandwidth_Hz)
```

</td>
<td valign="top">

```python
def fs(self):
    return (
        self.oversampling_factor
        * self.bandwidth_Hz)
```

</td>
<td valign="top">

```python
@property
def fs(self):
    return (
        self.oversampling_factor
        * self.bandwidth_Hz)
```

</td>
</tr>
</table>

| | 1. Attribute | 2. Method | 3. `@property` |
|---|---|---|---|
| Computed | once, at creation | at each call | at each read |
| Follows a change of the inputs? | **no** | yes | yes |
| In the class | `self.fs` | `self.fs()` | `self.fs` |
| In the main | `sim.fs` | `sim.fs()` | `sim.fs` |
| `sim.fs = 200` | accepted, no error | accepted, **replaces the method** | refused, `AttributeError` |

With the classical method, `()` is needed everywhere, in the class and in the main. If we forget it,
`factor * self.fs` gives:

```
TypeError: unsupported operand type(s) for *: 'int' and 'method'
```

### Benefit 1: `fs` follows the inputs

<u>Example:</u> same signal, same bandwidth, several sampling rates.

Suppose for example we want to study the effect of $F_s$ on the spectrum, on some signal.
We choose the signal, and fix its bandwidth $B$.

Regarding nb of samples $N$: if we let $N$ fix and changing $F_s$, we get a signal for different time window $T_{\text{win}}$, and thath's not very logical in comparison.
What we can do is to fix $T_{win}$, meaning we are observing the signal over the same time window $T_{\text{win}}$ and same $B$, and compute $N$ for every $F_s$, such that $N = T_{\text{win}} \times F_s$


```python
sim = SignalSim(choice_signal="sinc",bandwidth_Hz=30)     
#Instantiating a sinc signal, with B = 30 Hz

T_window_s = 4 # fixing an observation window

for factor in (4, 5, 6):
    sim.oversampling_factor = factor
    sim.nb_samples = int(T * sim.fs)     # sim.fs is already updated here
    # this shows the benefits of decorator
    sim.run()
```

| `oversampling_factor` | 4 | 5 | 6 |
|---|---|---|---|
| `fs` with `@property` (or a method) | 120 | 150 | 180 |
| `fs` with an attribute | 90 | 90 | 90 |

With the attribute there is **no error**: we would compare three identical simulations without
noticing it.

> [!IMPORTANT]
> The update comes from **computing the value inside a method**, not from the decorator itself.
> `@property` adds the simple syntax `sim.fs` and the protection below.

### Benefit 2: protection against a wrong assignment

`fs` is not an input, it is the result of `oversampling_factor * bandwidth_Hz`. 
It is true that in logical or engineering sense we choose `fs`, but since my simulation set up I choose $F_s = m \times B$, where $m$ (`oversampling_factor`) is some positive integer, and $B$ is usually fix, the true changing input is $m$ (`oversampling_factor`)

So this is a mistake:

```python
sim.fs = 200
# AttributeError: property 'fs' of 'SignalSim' object has no setter
```

With an attribute, it would be accepted, and the object would contradict itself: `fs` is 200, but the
inputs give 90. The right way is to change an input:

```python
sim.oversampling_factor = 200 / sim.bandwidth_Hz
sim.fs          # 200
```

`time_axis` and `sig_sampled` use the same protection: the methods write `_sig_sampled`, and the user
can only read `sim.sig_sampled`.

### Trade-off: what `@property` does not do

- **Only `fs` is updated.** After changing an input, `sig_sampled` keeps the old result until we call
  `sim.run()` again.
- **The inputs are not checked again.** `_validate()` runs only at creation, so
  `sim.oversampling_factor = 1` is accepted later, without any error.
- **The computation is hidden.** Nothing in `sim.fs` shows that a method runs. This is fine for one
  multiplication, but not for a long computation.

### Property or method?

For reading a value, `@property` is mostly **syntactic sugar**: a classical method also works. The
usual convention is:

| | Use | Example |
|---|---|---|
| Describes the object, quick to compute, changes nothing | `@property` | `sim.fs` |
| Does an action, takes time, needs arguments, or changes the object | method with `()` | `sim.generate_signal()` |

A simple test: if the user needs to know that something is being computed, use a method.

---

## 7. Summary

- An object holds its **inputs** and the **results it stores**: together, this is its shape.
- `@dataclass` generates `__init__`, `__repr__` and `__eq__` from the fields. Each name is written once.
- A line is a field if it has a **type hint** (except `ClassVar`).
- `field(init=False)`: belongs to the object, but is not an input.
- Keep a value **local** by default. If another method needs it, declare it at the top of the class as `None`.
- `None` means "not computed yet": check it, and raise a clear error.
