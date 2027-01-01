<!-- after image-filtering -->
<p>Imagine scanning a dark wall until you reach a bright window. Three neighboring pixel values are 10, 10 and 100. What should replace the middle pixel? That depends on whether you want a smoother wall or a map of the window frame.</p>
<p>Follow the plots and work through the questions on paper. All the results are already here. To check the implementation, turn on the Python examples or open the <a href="1-image-filters.md">notebook transcript</a>.</p>
<label><input type="checkbox" id="show-python"> Show Python examples throughout the article</label>
<!-- after local-filtering -->
<p>Start with the three values above. Their mean is 40. Slide one step to the right, over 10, 100 and 100, and the answer becomes 70. The sharp jump now passes through two intermediate shades. Watch what happens to that transition as the next plots widen the averaging window.</p>
<!-- after a-difference-filter -->
<p>Try subtracting the left neighbor from the right one. On our patch you get 100 − 10 = 90. Inside the wall you get 10 − 10 = 0. Add 20 to every value. What changes? When you compare with the convolution below, pay attention to the sign. Using the weights in their written order is cross-correlation. Convolution flips them first.</p>
<!-- after the-mean-filter -->
<p>Picture a 3 × 3 window straddling the corner of the white square. If four values are 1 and the other five are 0, the new center is 4/9. Move one column farther into the square. If six pixels are white, the response rises to 6/9. Look for these fractions in the output.</p>
<!-- after sobel-edge-filter -->
<p>Look for the dark middle of the bright square. A bright interior can have almost no local change. The two directional responses tell you which way brightness rises. Combining them into a magnitude lets you see boundaries in multiple directions.</p>
<!-- after denoising-filters -->
<p>Compare the learned weights just above. The top row is negative, the bottom row is positive and the middle row is close to zero. That pattern resembles a directional derivative. Now ask what happens when only one pixel is unusually bright. For [10, 10, 255], the mean jumps to about 92 but the median stays at 10.</p>
