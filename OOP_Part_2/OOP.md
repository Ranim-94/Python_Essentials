
# Decorators in OOP


## Points to be noted

- To be written by Claude

- Advantage of using @dataclass
  - make the table of comparison


## Important Points discussed with Claude while chatting

- what I learned before in OOP: I pass inputs attributes in constructor, so I can manipulate them and generate results
- this is true, but also there is a 2nd part:
  - What does the object hold during its life? 
    - The inputs plus any results it stores. These are its attributes, and together they make up its "shape
- So there is 2 part when using object and classes
  - when we call them: we pass only inputs
  - when the object start working, what is he holding: some results like `self._time_axis`, which can't be pass by the user
  - `init=False` expresses the same thing: "**this belongs to the object, but it isn't an input**

<u>2nd Argument: checking part</u>

The nice argument also why we declare `self._time_axis` in the top: we can do some checking, becuase order is not enforce during the run, and user may skip a step

<u>Example:</u>

```python
sim = SpectrumSim()
sim.compute_spectrum()      # before generate_signal()
```

To be filled by claude, and mentione the following points:

- since we declare `self._sig_sampled` in the top, we can do a checking inside `compute_spectrum`
  - TODO by claude: fill the code of validation `if self._sig_sampled is None: ...`

<u>3rd Argument: shape of the object</u>

When attributes are declared in a separated way, like for example `self._sig_sampled` inside the `generate_signal()`, we need to read every method to see what the object contains. However, when declaring them at the top of the class, the shape of the object becomes known directly from the start.
