# Training and inference fundamentals

<!-- trainee-navigation -->
[← Previous — Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) · [Next → — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md)
<!-- /trainee-navigation -->

## The loss fell. Did the new head learn?

![The loss drops from 1.8 to 0.6 while a selected head weight remains exactly 0.37 at three checkpoints.](../reading/assets/openings/lesson-04.svg)

<details>
<summary>Check your prediction</summary>

A single stationary weight proves little. Compare the whole head before and after one step, inspect its gradients and verify that the optimizer contains the new parameters. A trainable backbone can lower the loss by itself.

</details>

[Deep Learning syllabus](../syllabi/deep.md) · [Oriented detection](../../labs/research/04-oriented-detection.md) · [Ordinary-camera video](../../labs/research/05-video.md) · [RabbitMQ/SAM3](../../labs/research/05b-rabbitmq-sam3-detector.md)

Before training overnight, make one weight change on purpose. Pick a labelled crop, draw the target on the input and find the parameter that should learn from it.

## Follow one batch

An image often arrives as height × width × channels. A PyTorch convolution usually expects a batch followed by channels, height and width. Permute the axes before adding a batch dimension. Reshaping alone can give the right dimensions while mixing colours. Check dtype, range and device for both inputs and targets.

Trace channels, padding, stride and [receptive field](../reading/dl-cnns.md) through one block. Find where the residual path rejoins it and which normalization layers use running statistics.

Clear gradients unless you intend to accumulate them. Run the model and check whether the loss expects logits or probabilities. Inspect target dtype, ignored labels and the denominator used for averaging. Backpropagate, inspect gradients for each component and take an optimizer step. Compare the chosen weight before and after. Detaching a tensor or passing through NumPy can break the gradient path.

Try fitting two to eight fixed examples without augmentation. Then save and reload a fresh model. This isolates wiring problems before you test generalization. Seeds help reproduce runs, though devices, kernels and versions can still change results.

## Reopen the model

Store the architecture, configuration, state dictionary, class map, preprocessing, data provenance and selection rule. Record frozen and trained layers. Inspect missing and unexpected keys because a partially loaded head may still contain random weights. Include optimizer state when resuming training.

For inference, call `eval()` to change dropout and batch normalization behaviour. Use an inference or no-gradient context to avoid building a graph. Restore the previous mode on errors if the caller expects it. Save only the detached CPU values needed for reports.

## Attention and representation foundations

Follow [one attention calculation](../reading/dl-attention.md) from query and key shapes through scaling to the weighted values. With no position signal or order-dependent mask, permuting the inputs permutes self-attention outputs. In decoder cross-attention the decoder asks the questions and encoder memory supplies keys and values.

Compare a [self-supervised embedding](../reading/dl-self-supervision.md) with a supervised one. What happens to a small car when you pool patches? What happens to event order when you average frames? Read the required [open-model lesson](07-open-models.md) before interpreting similarity as confidence.

## Required applied pipeline

Complete [RabbitMQ, SAM3 pseudo-labels and detector training](../../labs/research/05b-rabbitmq-sam3-detector.md). Budget its 24 hours separately. Follow a mask into a box, record uncertainty and split by video. Use independent labels for evaluation. Explain how you bound GPU work and handle redelivery if a worker saves a result but crashes before acknowledgement.

<!-- trainee-navigation -->
[← Previous — Transfer learning, LoRA, quantization, compilation and inference](../reading/dl-deployment.md) · [Next → — Upgrade the detector to oriented boxes](../../labs/research/04-oriented-detection.md)
<!-- /trainee-navigation -->
