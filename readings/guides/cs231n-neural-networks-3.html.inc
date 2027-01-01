<!-- after learning -->
<aside class="first-pass"><strong>What would you check before starting another run?</strong>
<p>Read the <a href="#loss-function">loss curves</a> and <a href="#trainval-accuracy">training and validation accuracy</a>. If loss stays flat, check that one parameter changes after an update. If it explodes, try a smaller step on the same batch. If training improves while validation falls, inspect the split and compare errors on new recordings. Each symptom has several possible causes.</p>
<p>Use the <a href="#activation--gradient-distributions-per-layer">layer plots</a> if updates vanish. Keep the optimizer catalogue and search recipes for a specific problem.</p></aside>
