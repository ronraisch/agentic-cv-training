<!-- after reconstruction-from-two-views -->
<p>Start with a scale ambiguity. Imagine doubling the distance between cameras and doubling every scene coordinate relative to the first camera. The projected images stay the same. To report depth in meters in the example below, we supply the physical baseline and camera calibration.</p>
<!-- after triangulation -->
<h3>When can you trust the depth?</h3>
<p>Return to the <a href="part1-basics-and-two-view-geometry.html">two cameras</a>. Once you choose a matching pixel in the right view, you have a second ray. Their intersection gives a 3D point. With noisy pixels the rays can miss, so check how closely the estimate projects back onto both observations.</p>
<h2>Turn a shift into a distance</h2>
<p>For this rectified pair, the horizontal shift in pixels (disparity) is <strong>d = fB/Z</strong>. Moving the camera by B changes the horizontal coordinate from fX/Z to f(X − B)/Z. Subtract the two projections and X cancels. With focal length 240 pixels, baseline 0.2 m and disparity 12 pixels, the depth is 240 × 0.2 / 12 = 4 m.</p>
<iframe src="visuals/stereo-lab.html#depth" title="Triangulation with adjustable correspondence error" style="width:100%;height:570px;border:0"></iframe>
<p>Move the right match one pixel to the right. The measured shift falls to 11 pixels and the estimate rises to 4.36 m. At 12 m the true shift is only 4 pixels. Losing that same pixel now gives 16 m. Small parallax makes depth fragile.</p>
<!-- after computing-the-fundamental-matrix -->
<p>So far the camera relationship was known. Now work backwards. Each pair of matching image points constrains F. Follow how the equations accumulate, then check why the fitted matrix must have rank two.</p>
<!-- after automatic-computation-of-the-fundamental-matrix -->
<h2>What if both rays agree on the wrong window?</h2>
<p>A repeated facade can give a convincing intersection on the correct row. An occluded point may have no match at all. Leave it unmatched when evidence is weak. Check left-to-right and right-to-left matches, then inspect a separate point at a different depth.</p>
<p>For an unknown pair, RANSAC fits a candidate geometry from a small sample, counts consistent matches and repeats. Refit on the consensus and test on independent points. A wall of repeated windows can support the same wrong shift, so inspect the image content as well as the residuals. In the corridor example below, look for features that repeat at regular intervals. Which of them would you trust as independent checks?</p>
