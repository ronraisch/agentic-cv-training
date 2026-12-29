<!-- after camera-geometry -->
<h3>Where could this point appear in the other camera?</h3>
<p>Imagine two cameras looking straight down a road, mounted side by side. A small reflector lights up one pixel on the left. You know its direction, but a nearby reflector and a more distant one on the same ray produce exactly that pixel.</p>
<p>As you read the projection equations, try doubling all three coordinates of a point in the camera frame. Both ratios X/Z and Y/Z stay fixed. Even a perfectly calibrated camera loses that scale in a single view.</p>
<!-- after planar-transformations-for-image-transfer -->
<p>Watch the flat surfaces in the next examples. Four corresponding points in general position determine a homography. Try a fifth point on the plane, then a closer object. If the camera translated, the closer object can shift differently. That extra displacement is parallax.</p>
<!-- after epipolar-line -->
<h3>One pixel gives a ray</h3>
<p>Start the animation. The point moves along the left ray. Watch the left image stay fixed while the right projection slides. Both camera centers and the point define a plane. Where that plane cuts the right image you get an <strong>epipolar line</strong>. It limits the search to one line. It cannot tell you which of several similar reflectors is yours.</p>
<iframe src="visuals/stereo-lab.html" title="Two camera projections and the epipolar line" style="width:100%;height:570px;border:0"></iframe>
<p>These cameras have parallel axes and aligned image rows. For a general pair the line can tilt. Rectification warps the images to align corresponding rows. A single planar warp can align a flat sign, yet miss a closer pole because the two depths create different shifts.</p>
<p><strong>Try it.</strong> Pause the point and double the baseline from 0.2 to 0.4 m. Which image changes? The right camera moves, so its projection shifts twice as far from the left projection.</p>
<!-- after algebraic-representation-of-epipolar-geometry -->
<p>Connect the drawing to the algebra. Multiplying the first image point by F gives a line in the second image. A proposed match must lie on that line in an ideal pair. In <a href="part2-reconstruction-and-estimation.html#triangulation">Part 2</a> you will see how a single pixel along that line can change the depth.</p>
