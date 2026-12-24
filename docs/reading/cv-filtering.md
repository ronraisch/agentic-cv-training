# Signals, filters, edges and Fourier analysis

<!-- trainee-navigation -->
[← Previous — Computer Vision course videos and reading](cv.md) · [Next → — Hough voting, cameras, stereo and projective geometry](cv-geometry.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Which dark mark would you erase?

![A thin vertical stroke in a plate and a dark speck both produce the same intensity row, 100, 100, 0, 100, 100.](assets/openings/cv-filtering.svg)

Read just the highlighted row in each patch. Can you tell which one belongs on a licence plate?

<details>
<summary>Check your prediction</summary>

The middle row alone cannot tell a speck from the digit 1. The rows above and below carry the missing evidence. A filter that ignores them can make a cleaner image and a worse plate reader.

</details>

<details>
<summary>Jump to a concept</summary>

- [An image is a sampled signal](#an-image-is-a-sampled-signal)

- [Smoothing and separability](#smoothing-and-separability)

- [Template matching and edge detection](#template-matching-and-edge-detection)

- [Fourier intuition and implementation](#fourier-intuition-and-implementation)

- [Pyramids and sampling](#pyramids-and-sampling)

- [Choosing a filter for the LPR path](#choosing-a-filter-for-the-lpr-path)

</details>

## An image is a sampled signal

Imagine a white plate with a single black stroke. Across one row the intensities are [100, 100, 0, 100, 100]. A filter that removes a dark speck might also remove the only stroke separating two letters.

Each pixel samples a small part of the scene. A filter slides a grid of weights called a kernel across those samples. Multiply corresponding entries and add. Correlation uses the weights as written. Convolution reverses them along each axis first.

A camera lens spreads light before the sensor integrates it over a pixel. Sampling records those measurements on a grid, and quantization rounds them to available levels. A line narrower than a pixel may still affect brightness even if you cannot recover its width. Sampling twice as often helps only if the optics preserved the detail.

In $(f*g)[n]=\sum_k f[k]g[n-k]$, k runs over input positions and n picks the output position. As k increases, n − k decreases. That reversal distinguishes convolution from cross-correlation. Reversing a symmetric Gaussian changes nothing. Reversing a derivative kernel changes its sign. Convert unsigned pixels to floating point before testing that difference.

## Smoothing and separability

With weights [¼, ½, ¼], the middle output is 25 + 0 + 25 = 50. A separable two-dimensional blur does one horizontal pass and one vertical pass. For a 5 × 5 window that takes ten multiplications per output instead of 25.

![Watch the dark centre rise to 50 as the window moves. The two neighbouring outputs fall to 75.](assets/blur.gif)

Watch the dark centre rise to 50 as the window moves. The two neighbouring outputs fall to 75.

Try an equal-weight average on [0, 0, 9, 0, 0]. At the centre $\frac{0+9+0}{3}=3$. Both adjacent windows contain the same 9, so one narrow peak becomes three lower values. A uniform region stays constant because the weights sum to one. At a border, padding with zeros darkens a bright region while reflection can preserve it.

A two-dimensional kernel is separable when each entry is a row weight times a column weight. Substitute that product into the double sum. All horizontal terms can be added first and the resulting image filtered vertically. A Gaussian has this property. Its standard deviation sets the smoothing scale. A larger window merely gives more room to represent the tails at that scale.

<a name="start-with-a-case"></a>

## Smoothing a plate changes the evidence

The neighbours of the stroke now read 75. The jump from 100 down to 0 has shrunk to 75 down to 50. Decide how much blur to use by looking at the thinnest feature you need to read.

Compare the dark stroke in the opening example with the bright impulse in the code. The impulse uses equal weights and extra zeros to show where the response ends. Each output is a weighted vote from nearby inputs. Two strokes separated by a narrow gap may fill each other’s gap. Inspect the spacing between letters after filtering and again after resizing the plate for recognition.

![A cleaner image can lose the plate. Raw patch; Box average; Less noise; less detail](assets/cv-filtering-toy.svg)

```python
import numpy as np

signal = np.array([0, 0, 0, 9, 0, 0, 0], dtype=float)
kernel = np.ones(3) / 3
smoothed = np.convolve(signal, kernel, mode="same")
print(smoothed.tolist())
```

```text
[0.0, 0.0, 3.0, 3.0, 3.0, 0.0, 0.0]
```

### Self-check

A three-pixel uniform average sees the window [0, 9, 0]. What does it output at the centre?

- A. 9

- B. 27

- C. 3

- D. 0

<details>
<summary>Show answer and explanation</summary>

**C. 3**

The three equal weights are each 1/3, so the result is (0 + 9 + 0) / 3 = 3.

</details>

Change the blur radius and see which plate strokes survive an edge threshold. [Image filters playground](../playgrounds/image-filters.html)

## Template matching and edge detection

A template rewards agreement with a known pattern. A derivative filter rewards change. Sobel estimates change along two axes. Canny thins the strongest responses and keeps weaker edges connected to strong ones. A plate screw can pass all those tests.

To find a template, slide it across the image and score each window. A raw dot product rewards bright patches. Subtracting each patch mean and dividing by the product of the centred vector lengths makes normalized correlation insensitive to an additive brightness offset and positive gain. A perfectly flat patch has zero length after centring, so handle it explicitly.

Sobel smooths along one axis while estimating the derivative across the other. Combine horizontal and vertical responses for gradient magnitude and direction. Canny suppresses responses that are weaker than neighbours along the gradient direction. Hysteresis starts at a high threshold and follows connected responses down to a lower one. This can keep a faint border attached to a strong corner.

## Fourier intuition and implementation

Fourier analysis describes the row as a sum of waves. Slow waves describe broad lighting changes, fast waves describe fine stripes. Blur attenuates fast waves. In a spectrum display, shifting the zero frequency to the centre makes that easier to see.

A row of 64 pixels with a pattern repeating every eight pixels contains eight cycles. A discrete Fourier transform represents those cycles using complex coefficients. Magnitude measures how much of a wave is present. Phase records where the wave sits. Shift the row circularly by one pixel and the magnitude stays fixed while phase changes. This explains why two images can share a magnitude spectrum and place objects differently.

For vertical stripes the variation is horizontal, so the bright frequency peaks lie along the horizontal frequency axis. The zero-frequency coefficient is proportional to the sum of the image. Moving it to the centre is a display convention.

The zero-frequency term is also called DC. A camera brightness offset changes that coefficient. A change in focus attenuates high frequencies. For optical character recognition (OCR), compare the spectrum with the legibility of narrow strokes before trying to sharpen them. Boosting high frequencies amplifies noise as well.

**Optional · FFT filtering.** Multiplication in frequency corresponds to circular convolution in space. For a length-N signal and length-K kernel, pad both to at least N + K − 1 before using an FFT for linear convolution. Otherwise a feature leaving one edge can wrap around to the opposite side. For a small kernel, direct filtering may still be faster.

## Pyramids and sampling

Keep every other sample of [0, 100, 0, 100] and you get all black or all white depending on where you start. This false low-frequency pattern is aliasing. Smooth before shrinking. Repeating that pair of operations builds an image pyramid.

Halving the sampling rate halves the highest frequency you can represent without ambiguity. A pattern with three cycles per eight original pixels lies above the new limit of two. Once sampled it impersonates a slower wave. Blurring afterward cannot tell the two apart.

A Gaussian pyramid repeatedly smooths and downsamples. A Laplacian pyramid stores the difference between each level and an expanded version of the next coarser level. Add those differences back during reconstruction. Blending broad lighting changes at coarse levels and fine details locally can soften exposure seams.

### Self-check

Thin stripes change into a false coarse pattern after downsampling. Which preprocessing directly addresses that failure?

- A. Low-pass filter before downsampling

- B. Raise contrast after downsampling

- C. Use a smaller crop

- D. Add more edge sharpening

<details>
<summary>Show answer and explanation</summary>

**A. Low-pass filter before downsampling**

Reducing high-frequency detail before sampling lowers aliasing. Sharpening afterwards cannot recover the original frequency information.

</details>

## Choosing a filter for the LPR path

Compare two filters on the same plates. Save the edge image and the final recognized string for each. Count which characters changed. Cleaner-looking edges can still cost you a digit.

Pick a clean plate and one with glare. Hold the recognizer and crop fixed. Sweep the blur scale and edge thresholds and record the chosen quadrilateral, the rectified image and the text. A change can improve border selection while making letters harder to read. Reuse the original pixels for the final warp if filtering was needed only to estimate geometry.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://docs.opencv.org/3.0-beta/doc/py_tutorials/py_tutorials.html](https://docs.opencv.org/3.0-beta/doc/py_tutorials/py_tutorials.html)

</details>

**Try it yourself**

What does the blur return at the centre of [0, 100, 0]?

<details>
<summary>Check my reasoning</summary>

50 again. The dark stroke and bright spike have identical centre outputs. You need their neighbours to tell them apart.

</details>

<!-- trainee-navigation -->
[← Previous — Computer Vision course videos and reading](cv.md) · [Next → — Hough voting, cameras, stereo and projective geometry](cv-geometry.md)
<!-- /trainee-navigation -->
