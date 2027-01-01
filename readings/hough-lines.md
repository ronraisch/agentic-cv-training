<!-- reading-navigation -->
[← Previous · Morphological filtering](morphological-filtering.html) · [Contents](README.md) · [Next · Finding Lane Lines on the Road (optional) →](finding-lane-lines-on-the-road.md)
<!-- /reading-navigation -->

# Hough lines, intuitively

Dec 26, 2026 · @Ron

## The problem

You have edge pixels and want the straight lines hiding in them. The pixels arrive as an unsorted cloud: some lie on a line, many are clutter, and the line has gaps.

Least squares fits one line to all the points, so clutter drags it away. It also needs you to know which points belong together. The Hough transform needs neither: it lets every pixel state what it is compatible with, then counts agreement.

This post follows the line-detection part of Shree Nayar’s [Boundary Detection monograph](https://cave.cs.columbia.edu/Statics/monographs/Boundary%20Detection%20FPCV-2-2.pdf), in new words and with new figures.

## Flip the question

Instead of asking which points are on a line, ask which lines go through a point. Write a line as y = mx + c. Normally m and c are fixed, and x and y vary.

Now fix a pixel (x, y) and let m and c vary. The same equation reads c = y − xm, which is a straight line in the (m, c) plane. So the two spaces mirror each other:

| In the image | In parameter space |
| --- | --- |
| A point | A line: every (m, c) passing through that point |
| A line | A point: its (m, c) |
| Collinear points | Lines that cross at one point |

Take the pixels (1, 3), (2, 2) and (3, 1). Their parameter lines are c = 3 − m, c = 2 − 2m and c = 1 − 3m. All three cross at m = −1, c = 4, so the pixels lie on y = −x + 4.

## Why (ρ, θ)

Slope-intercept breaks on steep lines: m and c grow without bound, so no finite grid can hold them. Describe the line by its normal instead: the direction θ you walk from the origin to hit it squarely, and the distance ρ you walk.

```math
\rho = x\cos\theta + y\sin\theta
```

Now both parameters are bounded: θ spans 180°, and |ρ| never exceeds the image diagonal (origin at a corner). A pixel no longer maps to a straight line but to a sinusoid. Collinear pixels still meet at one point: the three above cross at θ = 45°, ρ ≈ 2.83.

Nayar writes it as x sin θ − y cos θ + ρ = 0, with θ the direction of the line itself. It is the same idea with a shifted angle and sign convention, so check which one your code uses.

![Three collinear points, their lines in (m, c) space and their sinusoids in (θ, ρ) space](images/image-ec3b69d3af6994c9.png)

Same three pixels in all panels. In both parameter spaces, their agreement is a single crossing.

## Voting

Cut the (θ, ρ) plane into a grid of counters, called the accumulator. Then:

1. Set every counter to zero.
2. For each edge pixel, step through the θ bins, compute ρ, and add 1 to that cell.
3. Find the local maxima. Each strong one is a line.

Every pixel votes for many wrong lines, but those votes scatter. Only the true line gets the same vote from many pixels. Clutter adds a low background, and a gap merely lowers the peak a little.

A peak says which infinite line, not where the segment starts or ends. To get segments, go back and check which edge pixels lie along it.

![A noisy line among random points, and the accumulator with one bright peak](images/image-9c67c09e46c54896.png)

Synthetic data: 60 noisy pixels on a line with θ = 60°, plus 90 random ones. The peak lands at θ = 58° with 38 votes, using 1° and 2 px bins.

## Bin size and noise

Real pixels are never exactly collinear, so their curves cross in a small cloud rather than at one point. Bin size decides what you see:

| Bins | What happens |
| --- | --- |
| Too coarse | Different lines fall into one cell and merge |
| Too fine | Votes for one line split across cells, and the peak sinks into the background |

![The same data voted into coarse, reasonable and fine accumulator bins](images/image-d80b43a18f6cfdd5.png)

Same data, three grids. Coarse: the peak (87) barely stands above other high cells (81). Fine: the line collects only 12 votes.

Two remedies help. Spread each vote over a small neighbourhood, strongest at the centre. After voting, apply non-maximum suppression so one line is not reported several times.

The same voting idea finds circles and other shapes. The catch is dimension: each extra parameter adds an axis to the accumulator, so memory and time grow quickly.

## Play with it

Hanbyul Joo’s [interactive Hough demo](hough-lines-demo.html) (Seoul National University) shows image space beside (θ, ρ) space. Stay on the Line Detection tab and try these in order:

| Try this | What to watch | What it teaches |
| --- | --- | --- |
| Press Clear, then click one point | One sinusoid appears | A pixel is every line through it |
| Add a second point, then hover over the crossing of the two curves | The previewed line runs through both points | A point in (θ, ρ) is a line in the image |
| Add a third point on that line, then one well off it | The third curve joins the crossing; the fourth misses it | Agreement means collinearity, and clutter does not move the peak |
| Press Single Line, then drag the θ and ρ sliders | The crossing moves across Hough space | Its position is the line’s orientation and offset |
| Raise Noise from 0 upward | The single crossing spreads into a cloud | Why bins need some width |
| Lower # Points, keeping noise high | The crossing gets harder to pick out | Peak strength is the amount of evidence |
| Press Rectangle, then Toggle Accumulator | Several bright spots, one per side | Each line is its own peak; parallel sides share θ |
| Press Circle Points with the accumulator on | See whether any peak stands out clearly | A line detector has no good answer for a circle |

Then open the Circle Detection tab. Each point now votes for possible centres, so set the radius slider wrong and watch the crossing fall apart.

<!-- reading-navigation -->
[← Previous · Morphological filtering](morphological-filtering.html) · [Contents](README.md) · [Next · Finding Lane Lines on the Road (optional) →](finding-lane-lines-on-the-road.md)
<!-- /reading-navigation -->
