# Signals, filters, edges and Fourier analysis

<!-- trainee-navigation -->
[← Previous — Computer Vision course videos and reading](cv.md) · [Next → — Hough voting, cameras, stereo and projective geometry](cv-geometry.md)
<!-- /trainee-navigation -->

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Can you erase a bright speck without losing the digit 1? Imagine looking at a license plate through a camera that gives you just one pixel across each stroke. One row through the digit looks exactly like one row through the speck.

![A five-pixel vertical line and one speck blur into different intensities.](assets/cv-plate.svg)

The same gray scale is used twice. The speck spreads over nine pixels. Inside the stroke each window sees three bright samples, so its middle stays three times as bright.

Here is the trick. Look above and below. That gives us enough evidence to separate these two marks in this constructed patch. We’ll figure out why a little blur helps and how a little more can ruin the result.

<details>
<summary>Jump to a concept</summary>

- [A pixel records light over an area. What gets lost?](#an-image-is-a-sampled-signal)

- [A threshold of 50 keeps the stroke and discards the speck](#start-with-a-case)

- [Two short passes reproduce a square blur](#smoothing-and-separability)

- [Find a whole character or follow its boundary?](#template-matching-and-edge-detection)

- [Skipping pixels can turn stripes into a solid patch](#pyramids-and-sampling)

- [Optional FFT filtering · separate spacing from position](#fourier-intuition-and-implementation)

- [Choose blur by reading the plate](#choosing-a-filter-for-the-lpr-path)

</details>

<a name="an-image-is-a-sampled-signal"></a>

## A pixel records light over an area. What gets lost?

Before you get an array, the lens spreads light, a sensor collects it and the camera converts each measurement to one of a finite set of levels. Think of an 8-bit grayscale image, with values from 0 to 255. If two highlights both saturate at 255, their difference is gone. If two strokes fall within one sample, the gap may be gone too. Dynamic range and spatial resolution limit different things.

Suppose an isolated bright sample measures 9. Replace it with the mean of three neighbors including itself. At its center we get (0 + 9 + 0) / 3 = 3. Move one step right. The 9 is still in view.

![Three windows include the central 9. Each gives 3.](assets/cv-spread.svg)

Each green output uses three original samples. Reading from a partly updated row would spread the peak unevenly.

```python
import numpy as np

signal = np.array([0, 0, 0, 9, 0, 0, 0], dtype=float)
kernel = np.ones(3) / 3
smoothed = np.convolve(signal, kernel, mode="same")
print(smoothed.tolist())
assert smoothed.tolist() == [0, 0, 3, 3, 3, 0, 0]
```

Here `same` returns seven outputs, with zeros beyond either end. A constant row of 9s would begin with 6. Reflecting the row at the boundary would give 9. A valid-only calculation skips incomplete windows and returns five values.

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

### Flip a difference kernel and a rising edge changes sign

A kernel is a small table of weights that slides across the input. Let f be the row, n the output position and g the weights at offsets k from −1 to 1. The sum below adds the three products. Correlation multiplies each weight by the sample at n + k. Convolution reverses the offset.

$$
(f*g)[n]=\sum_k g[k] f[n-k]
$$

Our mean is symmetric so the flip is invisible. On [0, 0, 9], weights [−1, 0, 1] give +9 by correlation and −9 by convolution. Put all the weight at k = 1 instead and convolution copies the previous sample, shifting the row right. These rules are linear because each weight distributes over a sum. That lets us predict a filtered image by adding up the responses to individual bright pixels.

<a name="start-with-a-case"></a>

## A threshold of 50 keeps the stroke and discards the speck

Return to the opening image. Each bright pixel is 225 and the background is zero. A radius of one gives a 3 × 3 window centered on the pixel, so the speck contributes 225 / 9 = 25. A window centered halfway down the stroke gives 675 / 9 = 75. Even a tip scores 450 / 9 = 50. Keep pixels scoring at least 50. If you use a strict greater-than comparison instead, both tips disappear. What happens if the window grows to five pixels across?

The experiment assumes zero outside the patch and measures the two original centers. At width five even the stroke center falls to 45. At width three the surviving mark is three columns wide. The windows immediately to its left and right see the same stroke pixels as the centered window. Recognizing a character and merely detecting a mark are different goals.

```python
import cv2
import numpy as np

patch = np.zeros((7, 9), np.uint8)  # rows, columns
patch[1:6, 2] = 225
patch[3, 6] = 225
for width in (1, 3, 5):
    y = cv2.blur(patch.astype(float), (width, width),
                 borderType=cv2.BORDER_CONSTANT)
    print(width, np.round(y[3, [2, 6]], 2).tolist())
```

```text
1 [225.0, 225.0]
3 [75.0, 25.0]
5 [45.0, 9.0]
```

**Did the 5 × 5 blur erase everything at threshold 50?** Both numbers we printed are below 50. Sketch a window that reaches the stroke and the speck at once. Predict where its center lands.

```python
print(np.argwhere(y >= 50).tolist())  # after the loop, width is 5
```

<details>
<summary>Where did that extra pixel come from?</summary>

The only survivor is [[3, 4]] in row, column order. Centered at x = 4, y = 3, the window catches all five stroke pixels and the speck. Their mean is 6 × 225 / 25 = 54. We have erased the real stroke and invented a bright spot in the gap. Checking just the two original centers missed it.

</details>

<a name="smoothing-and-separability"></a>

## Two short passes reproduce a square blur

Average the three rows through the stroke separately. Each gives 75. Their vertical mean is again 75. Why bother? When the window moves down one row, two horizontal results are ready to reuse. Over a large image a K × K box costs about 2K weighted samples per pixel in two passes, compared with K² directly. Keep intermediate results in floating point and use compatible boundary rules.

This works whenever the weight at row i and column j factors as aᵢbⱼ. The horizontal sum uses b, then a combines those sums vertically. Try using [1, 2, 1] / 4 both ways. The center gets (2/4)² = 1/4 and each corner gets (1/4)² = 1/16. Every row of the resulting grid is a multiple of the same row. This is what rank one means here. When rows differ in shape, the leading term of a singular value decomposition gives the closest rank-one approximation in squared error, but two passes can then change the answer.

A Gaussian gives nearer pixels more influence. It weights a sample at displacement (x, y) in pixels in proportion to exp(−(x² + y²)/(2σ²)). Splitting the exponent into a sum makes the exponential a product, so this blur separates too. Here σ is the blur scale in pixels. One σ from the center, a sample gets exp(−1/2) ≈ 0.61 times the center weight. Larger σ spreads influence farther. Widen the finite window to include those tails, then divide by the sum of included weights to preserve constant areas.

<a name="template-matching-and-edge-detection"></a>

## Find a whole character or follow its boundary?

Suppose a tiny template reads [0, 1, 0]. A brighter camera returns [10, 12, 10]. Subtract each row’s own mean. The first becomes [−1, 2, −1] / 3 and the second [−2, 4, −2] / 3. The second is exactly twice the first. Divide each centered row by its length and both become [−1, 2, −1] / √6. Multiply corresponding entries and sum. This dot product gives (1 + 4 + 1) / 6 = 1. Reverse the contrast to [12, 10, 12] and the score becomes −1. Sliding this calculation over a crop gives zero-mean normalized correlation. Skip flat windows where the length is zero. A tilted character can still score poorly because the samples no longer correspond.

To straighten a plate first, look for its border. Sobel estimates horizontal change by taking a right-minus-left difference in three rows and combining them with weights [1, 2, 1]. Swap axes for vertical change. These two components form a gradient pointing across the edge toward brighter pixels. Its length measures strength.

![A step becomes a ramp after averaging. Right minus left then gives two equally high peaks.](assets/cv-edge.svg)

Replicate the end values. The three-sample mean changes 0, 9 at the boundary to 3, 6. Right minus left on that row peaks twice. A thinning rule must decide how to handle ties.

A blurred step can give several strong responses across a single border. Canny thins these by keeping local maxima along the gradient direction. Hysteresis then starts at high-threshold pixels and follows connected responses above a lower threshold. Lower the latter too far and the border can join a nearby shadow. [Try changing blur and edge thresholds together.](../playgrounds/image-filters.html)

<a name="pyramids-and-sampling"></a>

## Skipping pixels can turn stripes into a solid patch

![Alternating dark and white stripes collapse to uniform dark or uniform white.](assets/cv-alias.svg)

Read the two lower blocks as separate results. Keep even columns and every sample is 20. Start one pixel later and every sample is 230. Averaging adjacent pairs first gives (20 + 230) / 2 = 125 either way.

This confusion between different signals after sampling is aliasing. A blur that suppresses rapid changes is a low-pass filter. A Gaussian pyramid blurs before each reduction to suppress fine patterns that the next grid cannot represent. To retain what vanished, expand each coarse image back to the previous size and save the signed difference from that finer image. Those differences plus the coarsest image form a Laplacian pyramid. Add the differences back in reverse order with the same expansion rule for reconstruction.

For intensities you can interpolate between samples. For a mask with class IDs 1 and 3, interpolation might invent class 2. Use nearest-neighbor sampling for discrete IDs.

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

<a name="fourier-intuition-and-implementation"></a>

## Optional FFT filtering · separate spacing from position

In a row of 32 samples a wave completing eight cycles has a four-pixel period. Move it one pixel and its phase changes by a quarter cycle. Its magnitude stays fixed under that circular shift. The discrete Fourier transform measures both quantities for each allowed frequency. With NumPy’s default forward normalization the zero-frequency term, called DC, is the sum. `fftshift` simply rearranges bins for display.

```python
import numpy as np
x = np.arange(32)
row = 100 + 20 * np.cos(2*np.pi*8*x/32)
a = np.fft.rfft(row)
b = np.fft.rfft(np.roll(row, 1))
assert np.isclose(a[0], 3200)
assert np.isclose(b[8] / a[8], -1j)
print(round(abs(a[8])), round(abs(b[8])))  # 320 320
```

Why 320? The constant contributes 32 × 100 = 3200 to DC. The cosine splits its amplitude between positive and negative frequencies. Each gets 32 × 20 / 2 = 320. The real-input transform `rfft` shows the positive member of this pair. A one-sample delay rotates it a quarter turn clockwise, multiplication by `-1j` in Python.

The fast Fourier transform (FFT) computes these coefficients efficiently. Convolution multiplies corresponding frequency coefficients because shifting a wave only changes its phase. The FFT treats the ends as adjacent. For linear convolution of lengths N and K, pad both to at least N + K − 1, multiply transforms, invert and crop with the kernel origin in mind. A low-pass filter attenuates fine detail, a high-pass filter suppresses slow changes. A sharp spectral cut has an oscillating spatial response and can leave ripples around a plate edge. A gradual cutoff softens that trade-off.

<a name="choosing-a-filter-for-the-lpr-path"></a>

## Choose blur by reading the plate

Run license plate recognition (LPR) on the same annotated crops with and without blur. Keep the display scale fixed and compare character errors by stroke width. If borders improve while digits disappear, try fitting the border on a smoothed copy and sampling the original for recognition. The next question is how to recover a straight border from scattered edge pixels.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [https://docs.opencv.org/3.0-beta/doc/py_tutorials/py_tutorials.html](https://docs.opencv.org/3.0-beta/doc/py_tutorials/py_tutorials.html)

</details>

<!-- trainee-navigation -->
[← Previous — Computer Vision course videos and reading](cv.md) · [Next → — Hough voting, cameras, stereo and projective geometry](cv-geometry.md)
<!-- /trainee-navigation -->
