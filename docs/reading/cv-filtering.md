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

- [A pixel records brightness. Its neighbours reveal the stroke](#an-image-is-a-sampled-signal)

- [A separable blur replaces a square kernel with two passes](#smoothing-and-separability)

- [A wider blur spreads a thin stroke across more pixels](#start-with-a-case)

- [Templates find familiar shapes. Gradients find edges](#template-matching-and-edge-detection)

- [Optional FFT convolution wraps around unless you pad](#fourier-intuition-and-implementation)

- [Downsampling stripes without a blur can erase every other colour](#pyramids-and-sampling)

- [Find the plate on a filtered copy and read the original pixels](#choosing-a-filter-for-the-lpr-path)

</details>

<a name="an-image-is-a-sampled-signal"></a>

## A pixel records brightness. Its neighbours reveal the stroke

A black stroke and a fleck of dirt walked into a camera. The sensor gave them both the number zero. That’s the trouble with trying to clean an image one pixel at a time.

![The same dark centre sits in a stripe on the left and in a dark region on the right.](assets/atlas/5-0.svg)

Before the sensor records a value, the lens spreads light and a finite pixel collects some of it. Sampling gives us a grid. Quantization rounds each measurement to an available level. A stroke narrower than a pixel can change its brightness without leaving enough evidence to recover its width.

Read one row from the plate. Put a small list of weights, called a kernel, over three pixels. Multiply corresponding entries and add. Moving the window one place gives the next result. Applied in the written order this is correlation. In convolution the kernel is reversed. Here’s where the reversal hides in the usual notation.

$(f*g)[n]=\sum_k f[k]g[n-k]$

Fix the output position n. As the input index k increases, n − k decreases. A symmetric blur survives that reversal unchanged. A filter like [−1, 0, 1] reverses its sign. Convert unsigned bytes to a signed or floating type before you try it.

<a name="smoothing-and-separability"></a>

## A separable blur replaces a square kernel with two passes

Place [¼, ½, ¼] over [100, 0, 100]. The centre becomes 25 + 0 + 25 = 50. Move the window one step and you get 75. A stroke that used to differ from its neighbour by 100 now differs by only 25. Watch the two sides of the stroke move together.

![Watch the dark centre rise to 50 as the window moves. The two neighbouring outputs fall to 75.](assets/blur.gif)

Watch the dark centre rise to 50 as the window moves. The two neighbouring outputs fall to 75.

Try the opposite problem. One bright sample in a dark row reads [0, 0, 9, 0, 0]. Give all three positions equal weight. The middle value is $\frac{0+9+0}{3}=3$. Each adjacent window sees the same 9, so the peak has spread into a low plateau. If weights sum to one, a constant region stays constant. Near the boundary, zero padding can darken it. Reflection often avoids that particular artefact.

In two dimensions, form a square of weights by multiplying a vertical list by a horizontal one. The inner sum is now a row filter and the outer sum a column filter. That’s a separable kernel. For a five-by-five Gaussian, two passes need ten multiplications per output instead of 25. Its standard deviation sets the smoothing scale. Window size determines how much of the tail you retain.

<a name="start-with-a-case"></a>

## A wider blur spreads a thin stroke across more pixels

Run the impulse example with two extra zeros. Change the kernel to five equal weights. Before looking at the result, predict how many nonzero entries you’ll see and whether their sum changes.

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

The sum survives when the whole response fits. Fine structure may not. Try two bright strokes with a one-pixel gap. A blurred image can look cleaner precisely because the gap you needed has disappeared.

![A cleaner image can lose the plate. Raw patch; Box average; Less noise; less detail](assets/cv-filtering-toy.svg)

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

[Image filters playground](../playgrounds/image-filters.html)

<a name="template-matching-and-edge-detection"></a>

## Templates find familiar shapes. Gradients find edges

Our plate reader needs both the border and the digits. For a known symbol, slide a template over the crop and compare corresponding intensities. A raw dot product rewards bright windows. Subtract both patch means and divide by the product of the centred vector lengths to compare shape independently of offset and positive gain. Handle flat patches separately because their centred length is zero.

| Brightness | Left | Right | Change |
| --- | --- | --- | --- |
| Dim | 10 | 40 | +30 |
| Bright | 110 | 140 | +30 |

What if the illumination changes but the edge remains? Sobel estimates change across one direction while smoothing along the other. Combine the two derivatives to find the steepness and direction of the change. Canny keeps local peaks along that direction, then follows connected weak responses from strong ones. A bolt has an excellent edge, unfortunately. Geometry will have to tell us whether it belongs to the frame.

<a name="fourier-intuition-and-implementation"></a>

## Optional FFT convolution wraps around unless you pad

| Last impulse | 0 | 0 | 0 | 1 | — |
| --- | --- | --- | --- | --- | --- |
| Circular | 1 | 0 | 0 | 1 | — |
| Padded | 0 | 0 | 0 | 1 | 1 |

### Optional · Compare padded and circular FFT filtering

Shrink the plate and fine stripes can masquerade as broad bands. To see why, draw 64 pixels with a pattern repeating every eight. That’s eight cycles across the row. The discrete Fourier transform gives each possible wave a complex coefficient. Its magnitude describes how strongly that wave contributes and its phase tells you where the pattern sits.

Shift the row circularly by one pixel. Magnitudes stay fixed while phases change. Vertical stripes vary horizontally, so their peaks lie on the horizontal frequency axis. The zero-frequency term, or DC, is proportional to total brightness. Moving it to the centre of the display changes only the layout.

A direct length-K filter spends roughly K operations per output on a long row of N pixels, or O(NK) work. A fast Fourier transform (FFT) of padded length M costs O(M log M). Two forward transforms, M multiplications and an inverse transform still cost O(M log M). That can help with large filters. On short filters, padding and temporary arrays may cost more than the arithmetic you save.

Multiplying spectra performs circular convolution. If your real plate doesn’t wrap around, pad a length-N row and length-K filter to at least N + K − 1 before multiplying their FFTs. Compare with direct convolution on a short row first. For tiny kernels the simpler loop may win.

Try [0, 0, 0, 1] with [1, 1]. The full linear result is [0, 0, 0, 1, 1]. With a four-point circular transform the final one wraps to the front, giving [1, 0, 0, 1]. Pad both to at least five before transforming. To reproduce a reflected boundary, extend the input by reflection before padding and crop the desired region afterwards.

<a name="pyramids-and-sampling"></a>

## Downsampling stripes without a blur can erase every other colour

Hide every other sample in a row of alternating black and white pixels. Which colour is the entire row now? Shift the starting position one pixel and try again.

![The two sampling phases disagree on every output, even though the original row is identical.](assets/worked/cv-filtering-0.svg)

The two sampling phases disagree on every output, even though the original row is identical.

```python
stripe = [0, 100] * 4
print(stripe[::2], stripe[1::2])
print([(a+b)/2 for a, b in zip(stripe[::2], stripe[1::2])])
```

```text
[0, 0, 0, 0] [100, 100, 100, 100]
[50.0, 50.0, 50.0, 50.0]
```

Two completely different flat signals came from the same striped source. This is aliasing. Once you keep only half the samples, the highest representable frequency halves too. A blur applied before sampling suppresses the frequencies that would impersonate slower patterns. A blur applied afterward cannot recover the missing stripes.

Repeat the blur and reduction to make a Gaussian pyramid. Expand each smaller level and subtract it from the level above to keep the missing detail. These difference images, plus the coarsest level, form a Laplacian pyramid. Adding the differences back lets you reconstruct an image or blend illumination at a broader scale than fine detail.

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

<a name="choosing-a-filter-for-the-lpr-path"></a>

## Find the plate on a filtered copy and read the original pixels

Keep two copies of the original plate. On the first, tune blur and edge thresholds to locate its corners. Use those corners to warp the untouched second copy. Compare the recognized text with a version that also blurs the pixels given to OCR.

![Three bright strokes on the original plate blend together under a wide filter.](assets/atlas/5-6.svg)

Check the thinnest letter and a bright bolt. If the border gets better while the letters get worse, you’ve found two different jobs for two different versions of the same photograph.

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
