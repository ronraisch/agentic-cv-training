<!-- after-title -->
<aside class="first-pass"><strong>Move a polygon into a crop.</strong> Use the <a href="#rules-of-broadcasting">three rules</a> and <a href="#centering-an-array">centering example</a>. The surface plot is optional.
<p>Store four (x, y) vertices as rows of a (4, 2) array. Subtract the crop origin (10, 20) from every row. Where does (13, 24) land?</p>
<details><summary>Check the shape and one vertex</summary><p>The length-two origin aligns with the last axis. You get four pairs, including (3, 4). A (4, 1) offset would also run, but it would shift both coordinates in each row by the same amount. Check a value as well as the shape.</p></details></aside>
