<!-- after-title -->
<aside class="first-pass"><strong>How much of a pretrained model should you change?</strong>
<p>Start with the curves below. With a few labels and a similar camera, try a frozen feature extractor first. With more labels or a different sensor, compare updating the last block too. A change from RGB to four bands requires an explicit input mapping or a change to the first layer. Check whether the smallest target still occupies enough pixels at the chosen resolution.</p>
<details><summary>Try the comparison in PyTorch</summary>
<p>Start each run with the same locally loaded EfficientNet-B0 weights, new classifier and data split. In torchvision the classifier includes dropout. The function below configures one training phase after the model and classifier are on the intended device. Call it once per phase. Keep frozen batch statistics fixed when entering each training epoch.</p>
<pre><code>import torch

def configure(model, tune_last):
    model.requires_grad_(False)
    model.classifier.requires_grad_(True)
    model.features[-1].requires_grad_(tune_last)
    groups = [{"params": model.classifier.parameters(), "lr": 1e-3}]
    if tune_last:
        groups.append({"params": model.features[-1].parameters(), "lr": 1e-4})
    return torch.optim.AdamW(groups)

def start_epoch(model, tune_last):
    model.train()
    model.features.eval()
    if tune_last:
        model.features[-1].train()</code></pre>
<p>Run the same batches and use <code>model.eval()</code> for validation. Compare held-out performance and training time. If only the training score improves, inspect errors by sensor before unfreezing more layers.</p></details></aside>
