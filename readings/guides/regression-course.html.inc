<!-- after-title -->
<aside class="first-pass"><strong>What does one large miss cost?</strong>
<p>Read the <a href="#linear-regression-linear_regression_equation">equation</a> and <a href="#loss-types_of_loss">compare losses</a>. If you predict 2 and observe 12, the absolute error is 10 and the squared error is 100. Double the miss. Which penalty quadruples?</p>
<p>Try the <a href="#parameters-exercise">parameter exercise</a>, work one <a href="#gradient-descent">gradient update</a> and take the <a href="#quiz">quiz</a>. For one row with x = 2, y = 12, fixed bias 0 and weight 1, what does a step of size 0.01 do?</p>
<details><summary>Check the step</summary><p>For loss (wx − y)² the derivative is 2x(wx − y) = −40. Subtract 0.01 × (−40) from 1 to get 1.4. The prediction rises to 2.8 and the squared error falls to 84.64.</p></details></aside>
