# Python guide

Use the Python package to generate holograms in a script or notebook.
The examples use the default Arrizón encoding.

## Install

```sh
python -m pip install spadecgh
```

## Make a hologram

This makes an HG(1, 0) hologram on the default 1920 × 1080 grid, with 8 μm pixels, sigma = 100 μm, and carrier (500, 0).

```python
from spadecgh import CGH, HG

cgh = CGH(sigma=100)
cgh.add_modes(HG(1, 0), nx_list=500, ny_list=0)
cgh.cal(algorithm="arrizon")
cgh.show()
```

`CGH` holds the settings and mode list.
`cal()` calculates the hologram and stores it.
`show()` opens the calculated image in the system viewer.

Here is a 192 × 192 pixel center crop of the result.

![Center crop of the HG(1, 0) hologram.](img/examples/hg-1-0-detail.webp)

## Read the result

```python
pixels = cgh.result()
print(pixels.shape)  # (1080, 1920)
print(pixels.dtype)  # uint8
```

`result()` returns the stored array.
Call `cal()` again after changing modes or settings.

## Save the result

`show()` opens the image without writing a file.
To write an image, use `save()`:

```python
cgh.save("hg_1_0.bmp")
```

If the file already exists, choose a new name or pass `override=True`.
`show()` needs a desktop image viewer; use `save()` on a headless machine.

## Set up your SLM

Create an `SLM` with the device resolution in `(width, height)` order and the pixel size in micrometers. Pass the instance to `CGH` with `slm_obj=`.

```python
from spadecgh import CGH, LG, SLM

slm = SLM(resolution=(1024, 768), pixel_size=10)
cgh = CGH(sigma=100, slm_obj=slm)
cgh.add_modes(LG(1, 0), nx_list=500, ny_list=0)
cgh.cal()
cgh.show()
```

Use your device's specifications. The width and height must be positive whole numbers, and the pixel size must be positive.
Creating an `SLM` builds the coordinate grid. Reuse the instance for calculations with the same device settings.

Here is a center crop of the LG(1, 0) hologram.

![Center crop of the LG(1, 0) hologram.](img/examples/lg-1-0-detail.webp)

## Modes and shifts

`HG(n, m, x_shift=0, y_shift=0)` and `LG(l, p, x_shift=0, y_shift=0)`.
HG indices and the LG radial index are nonnegative integers.
The LG azimuthal index can be negative.
Shifts are in micrometers; a positive X shift moves the mode left, and a positive Y shift moves it down.

## Add several modes

Each `add_modes()` call appends to the mode list.
Give each mode its own carrier:

```python
cgh = CGH(sigma=100)
cgh.add_modes(HG(0, 0), nx_list=500, ny_list=50)
cgh.add_modes(HG(0, 1), nx_list=500, ny_list=-50)
cgh.cal()
cgh.show()
```

All three lists must have the same length when they are passed in one call.

## Superposition modes (PM)

Use `+` and `-` to combine modes under one carrier:

```python
cgh = CGH(sigma=100)
cgh.add_modes(HG(0, 0) - HG(1, 0), nx_list=500, ny_list=0)
cgh.cal()
cgh.show()
```

The field is `(HG(0, 0) - HG(1, 0)) / sqrt(2)`.

Here is a center crop of the result.

![Center crop of the HG(0, 0) minus HG(1, 0) hologram.](img/examples/pm-minus-detail.webp)

## Use the C++ backend

Python is the default backend.
The PyPI package includes a precompiled C++ library for Linux, macOS, and Windows, so no extra build step is needed.
To use the native library:

```python
cgh.cal(backend="cpp", algorithm="arrizon")
```

If you see `C++ engine is not available`, use `backend="python"` instead, or reinstall the package from PyPI:

```sh
python -m pip install --force-reinstall spadecgh
```

If the problem persists after reinstalling, please open an issue in [GitHub Issues](https://github.com/huchaoning/spadecgh/issues) and include your operating system and installation details.
