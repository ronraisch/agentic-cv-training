<!-- after-title -->
<aside class="first-pass"><strong>Which pixels affected the chosen class score?</strong>
<p>Compare the <a href="#lets-try-another-image">two overlays</a> before reading the explanation. Use the same image and last spatial layer, then change the target class. A highlighted region is evidence for a hypothesis. Test it by masking the region and measuring the score again.</p>
<details><summary>Compute the map from a PyTorch forward pass</summary>
<p>Keep the model in evaluation mode with gradients enabled. Pass the class score before softmax and the feature tensor used to compute it, shaped batch × channels × height × width. Use one image at a time. Run a fresh forward pass for each class.</p>
<pre><code>import torch

def grad_cam(score, features):
    gradient, = torch.autograd.grad(score, features)
    weights = gradient.mean(dim=(-2, -1), keepdim=True)
    return (features * weights).sum(dim=1).relu()</code></pre>
<p>Resize the result to the input grid. Compare the same mask with two replacement strategies in the <a href="cam-metrics.html">evaluation example</a>.</p></details></aside>
