<!-- reading-navigation -->
[← Previous · Transposed convolution](transposed-conv.md) · [Contents](README.md) · [Next · Sequence Modeling with CTC — handwritten text and alignment →](sequence-modeling-with-ctc.md)
<!-- /reading-navigation -->

> [Reading index](README.md) · [Original](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/Mask2Former/Inference_with_Mask2Former.ipynb) · [Pinned source](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/Mask2Former/Inference_with_Mask2Former.ipynb)<br>
> Niels Rogge · MIT · [LICENSE](licenses/Transformers-Tutorials-LICENSE.txt)<br>
> Markdown edition. Formatting and resource links converted for this collection.

---

<a href="https://colab.research.google.com/github/NielsRogge/Transformers-Tutorials/blob/master/Mask2Former/Inference_with_Mask2Former.ipynb" target="_parent"><img src="media/a590b05e22690c59d120ad56.svg" alt="Open In Colab"/></a>

# Inference with Mask2Former

[Mask2Former](https://huggingface.co/docs/transformers/main/en/model_doc/mask2former) is a very nice new model from Meta AI, capable of solving any type of image segmentation (whether it's instance, semantic or panoptic segmentation) using the same architecture. The model improves upon [DETR](https://huggingface.co/docs/transformers/model_doc/detr) and [MaskFormer](https://huggingface.co/docs/transformers/model_doc/maskformer) by incorporating masked attention in its Transformer decoder.

<img src="media/68035dee0f17c1423908671a.jpg" alt="drawing" width="500"/>

In this notebook, we'll illustrate inference with this model (i.e. making predictions on a new image) for panoptic, semantic and instance segmentation.

## Set-up environment

First, we install 🤗 Transformers. We install from Github here since the Mask2Former model is brand new at the time of writing.


```python
!pip install -q git+https://github.com/huggingface/transformers.git
```



```text
  Installing build dependencies ... [?25l[?25hdone
  Getting requirements to build wheel ... [?25l[?25hdone
  Preparing metadata (pyproject.toml) ... [?25l[?25hdone
[2K     [90m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m [32m7.6/7.6 MB[0m [31m67.7 MB/s[0m eta [36m0:00:00[0m
[2K     [90m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━[0m [32m182.4/182.4 KB[0m [31m14.8 MB/s[0m eta [36m0:00:00[0m
[?25h  Building wheel for transformers (pyproject.toml) ... [?25l[?25hdone
```


## Define model

Next, we instantiate a Mask2Former model from the [hub](https://huggingface.co/models?other=mask2former), along with its image processor.

Note that the authors open-sourced many checkpoints, trained on instance, semantic and panoptic segmentation datasets. Here we load a Mask2Former checkpoint trained on the COCO-panoptic dataset.


```python
from transformers import AutoImageProcessor, Mask2FormerForUniversalSegmentation

processor = AutoImageProcessor.from_pretrained("facebook/mask2former-swin-base-coco-panoptic")
model = Mask2FormerForUniversalSegmentation.from_pretrained("facebook/mask2former-swin-base-coco-panoptic")
```



```text
Downloading:   0%|          | 0.00/537 [00:00<?, ?B/s]
```



```text
Downloading:   0%|          | 0.00/9.12k [00:00<?, ?B/s]
```



```text
Downloading:   0%|          | 0.00/432M [00:00<?, ?B/s]
```


## Load image

I usually run inference on the cats image. It's part of the COCO dataset 🐈.


```python
from PIL import Image
import requests

url = 'http://images.cocodataset.org/val2017/000000039769.jpg'
image = Image.open(requests.get(url, stream=True).raw)
image
```


![](media/cf6f3c4befa148732c7453e0.png)

We prepare the image for the model using the image processor.


```python
inputs = processor(images=image, return_tensors="pt")
for k,v in inputs.items():
  print(k,v.shape)
```



```text
pixel_values torch.Size([1, 3, 384, 384])
pixel_mask torch.Size([1, 384, 384])
```


## Forward pass

Next, we can forward the `pixel_values` and `pixel_mask` through the model. We use the `torch.no_grad()` context manager as we don't need gradients to be computed (this is only useful when training a model). This will save us a lot of memory.


```python
import torch

with torch.no_grad():
  outputs = model(**inputs)
```


## Visualize

For visualization, we can postprocess the outputs of the model. In case of panoptic segmentation, the model predicts 2 things per image: 1) a segmentation map 2) a corresponding segments_info (which contains more information regarding the segments in the segmentation map).


```python
# you can pass them to processor for postprocessing
results = processor.post_process_panoptic_segmentation(outputs, target_sizes=[image.size[::-1]])[0]
print(results.keys())
```



```text
`label_ids_to_fuse` unset. No instance will be fused.
```



```text
dict_keys(['segmentation', 'segments_info'])
```



```python
for segment in results['segments_info']:
  print(segment)
```



```text
{'id': 1, 'label_id': 15, 'was_fused': False, 'score': 0.998756}
{'id': 2, 'label_id': 15, 'was_fused': False, 'score': 0.997873}
{'id': 3, 'label_id': 65, 'was_fused': False, 'score': 0.997116}
{'id': 4, 'label_id': 65, 'was_fused': False, 'score': 0.974273}
{'id': 5, 'label_id': 57, 'was_fused': False, 'score': 0.956032}
```


In this case, the model has recognized 5 different segments in the image.


```python
segment_to_label = {segment['id']: segment['label_id'] for segment in results["segments_info"]}
print(segment_to_label)
```



```text
{1: 15, 2: 15, 3: 65, 4: 65, 5: 57}
```


Let's visualize the binary mask of the first segment:


```python
import numpy as np

def get_mask(segment_id):
  print("Visualizing mask for:", model.config.id2label[segment_to_label[segment_id]])

  mask = (results['segmentation'].numpy() == segment_id)
  visual_mask = (mask * 255).astype(np.uint8)
  visual_mask = Image.fromarray(visual_mask)

  return visual_mask

# note: segment with id == 0 means "background",
# so we visualize segment with id == 1 here
get_mask(segment_id=1)
```



```text
Visualizing mask for: cat
```


![](media/de63e09ac1525e5bd47a0044.png)

We can create a single visualization for all segments:


```python
from collections import defaultdict
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib import cm

def draw_panoptic_segmentation(segmentation, segments_info):
    # get the used color map
    viridis = cm.get_cmap('viridis', torch.max(segmentation))
    fig, ax = plt.subplots()
    ax.imshow(segmentation)
    instances_counter = defaultdict(int)
    handles = []
    # for each segment, draw its legend
    for segment in segments_info:
        segment_id = segment['id']
        segment_label_id = segment['label_id']
        segment_label = model.config.id2label[segment_label_id]
        label = f"{segment_label}-{instances_counter[segment_label_id]}"
        instances_counter[segment_label_id] += 1
        color = viridis(segment_id)
        handles.append(mpatches.Patch(color=color, label=label))
        
    ax.legend(handles=handles)

draw_panoptic_segmentation(**results)
```


![](media/46f27247dfeee85b76a060b0.png)

Here, we can see that the model is capable of detecting the individual cats and remotes in the image. Semantic segmentation on the other hand would just create a single mask for the "cat" category.

## Inference (semantic segmentation)

We can do the same as above, but with a checkpoint fine-tuned on a semantic segmentation dataset (in this case, CityScapes).


```python
from transformers import AutoImageProcessor, Mask2FormerForUniversalSegmentation

processor = AutoImageProcessor.from_pretrained("facebook/mask2former-swin-small-cityscapes-semantic")
model = Mask2FormerForUniversalSegmentation.from_pretrained("facebook/mask2former-swin-small-cityscapes-semantic")
```



```text
Downloading:   0%|          | 0.00/536 [00:00<?, ?B/s]
```



```text
Downloading:   0%|          | 0.00/77.3k [00:00<?, ?B/s]
```



```text
Downloading:   0%|          | 0.00/276M [00:00<?, ?B/s]
```


Let's load an image from the CityScapes dataset.


```python
from PIL import Image
import requests

url = 'https://cdn-media.huggingface.co/Inference-API/Sample-results-on-the-Cityscapes-dataset-The-above-images-show-how-our-method-can-handle.png'
image = Image.open(requests.get(url, stream=True).raw)
image
```


![](media/385badbcde1ce2992baefcea.png)


```python
inputs = processor(images=image, return_tensors="pt")
for k,v in inputs.items():
  print(k,v.shape)
```



```text
pixel_values torch.Size([1, 3, 384, 384])
pixel_mask torch.Size([1, 384, 384])
```



```python
import torch

# forward pass
with torch.no_grad():
  outputs = model(**inputs)
```



```python
# you can pass them to processor for postprocessing
predicted_map = processor.post_process_semantic_segmentation(outputs, target_sizes=[image.size[::-1]])[0]
print(predicted_map.shape)
```



```text
torch.Size([338, 676])
```


We can draw the semantic segmentation map (with one label per pixel) over the image:


```python
# generate random color palette, which maps each class to a RGB value
color_palette = [list(np.random.choice(range(256), size=3)) for _ in range(len(model.config.id2label))]
print(color_palette)
```



```text
[[194, 131, 19], [8, 173, 172], [161, 129, 38], [139, 103, 18], [42, 23, 224], [210, 252, 132], [117, 203, 202], [182, 144, 101], [23, 162, 63], [11, 12, 193], [234, 162, 142], [17, 205, 254], [186, 59, 235], [91, 65, 83], [23, 146, 236], [222, 224, 240], [147, 233, 35], [241, 211, 153], [77, 59, 114]]
```



```python
from torch import nn
import numpy as np
import matplotlib.pyplot as plt

seg = predicted_map
color_seg = np.zeros((seg.shape[0], seg.shape[1], 3), dtype=np.uint8) # height, width, 3
palette = np.array(color_palette)
for label, color in enumerate(palette):
    color_seg[seg == label, :] = color
# Convert to BGR
color_seg = color_seg[..., ::-1]

# Show image + mask
img = np.array(image) * 0.5 + color_seg * 0.5
img = img.astype(np.uint8)

plt.figure(figsize=(15, 10))
plt.imshow(img)
plt.show()
```


![](media/f8fc0fff991ea20e40631ca1.png)

## Inference (instance segmentation)

Inference for instance segmentation is very similar.


```python
from transformers import AutoImageProcessor, Mask2FormerForUniversalSegmentation

processor = AutoImageProcessor.from_pretrained("facebook/mask2former-swin-large-coco-instance")
model = Mask2FormerForUniversalSegmentation.from_pretrained("facebook/mask2former-swin-large-coco-instance")
```



```text
Downloading:   0%|          | 0.00/536 [00:00<?, ?B/s]
```



```text
Downloading:   0%|          | 0.00/79.8k [00:00<?, ?B/s]
```



```text
Downloading:   0%|          | 0.00/866M [00:00<?, ?B/s]
```



```python
from PIL import Image
import requests

url = 'http://images.cocodataset.org/val2017/000000039769.jpg'
image = Image.open(requests.get(url, stream=True).raw)
image
```


![](media/cf6f3c4befa148732c7453e0.png)


```python
inputs = processor(images=image, return_tensors="pt")
for k,v in inputs.items():
  print(k,v.shape)
```



```text
pixel_values torch.Size([1, 3, 384, 384])
pixel_mask torch.Size([1, 384, 384])
```



```python
import torch

# forward pass
with torch.no_grad():
  outputs = model(**inputs)
```



```python
outputs.keys()
```



```text
odict_keys(['class_queries_logits', 'masks_queries_logits', 'auxiliary_logits', 'encoder_last_hidden_state', 'pixel_decoder_last_hidden_state', 'transformer_decoder_last_hidden_state'])
```



```python
torch.where(outputs.class_queries_logits.argmax(-1) == 65)
```



```text
(tensor([0, 0]), tensor([160, 189]))
```



```python
outputs.masks_queries_logits[:,160,:,:]
```



```text
tensor([[[-57.3604, -52.2746, -55.8455,  ..., -39.2038, -39.7636, -34.8473],
         [-52.4945, -44.0748, -46.1515,  ..., -36.1673, -37.7079, -36.1623],
         [-47.0700, -43.9511, -46.3370,  ..., -36.8733, -37.5107, -33.8299],
         ...,
         [-42.7252, -33.3796, -30.8705,  ..., -27.8720, -29.3124, -32.5045],
         [-42.6496, -35.6148, -31.9487,  ..., -28.3470, -30.6528, -41.5679],
         [-48.2212, -46.5961, -43.7919,  ..., -30.5302, -33.8670, -28.0399]]])
```



```python
# you can pass them to processor for postprocessing
results = processor.post_process_instance_segmentation(outputs, target_sizes=[image.size[::-1]], threshold=0.9)[0]
print(results.keys())
```



```text
dict_keys(['segmentation', 'segments_info'])
```



```python
results['segmentation']
```



```text
tensor([[2, 2, 2,  ..., 2, 2, 2],
        [2, 2, 2,  ..., 2, 2, 2],
        [2, 2, 2,  ..., 2, 2, 2],
        ...,
        [2, 2, 2,  ..., 2, 2, 2],
        [2, 2, 2,  ..., 2, 2, 2],
        [2, 2, 2,  ..., 2, 2, 2]], dtype=torch.int32)
```



```python
for segment in results['segments_info']:
  print(segment)
```



```text
{'id': 1, 'label_id': 15, 'was_fused': False, 'score': 0.990473}
{'id': 2, 'label_id': 57, 'was_fused': False, 'score': 0.963791}
{'id': 3, 'label_id': 15, 'was_fused': False, 'score': 0.995871}
{'id': 4, 'label_id': 65, 'was_fused': False, 'score': 0.968681}
{'id': 5, 'label_id': 65, 'was_fused': False, 'score': 0.996843}
```



```python
segment_to_label = {segment['id']: segment['label_id'] for segment in results["segments_info"]}
print(segment_to_label)
```



```text
{1: 15, 2: 57, 3: 15, 4: 65, 5: 65}
```



```python
import numpy as np

def get_mask(segment_id):
  print("Visualizing mask for:", model.config.id2label[segment_to_label[segment_id]])

  mask = (results['segmentation'].numpy() == segment_id)
  visual_mask = (mask * 255).astype(np.uint8)
  visual_mask = Image.fromarray(visual_mask)

  return visual_mask

# note: segment with id == 0 means "background",
# so we visualize segment with id == 1 here
get_mask(segment_id=1)
```



```text
Visualizing mask for: cat
```


![](media/3b1adcc8bb9328935449b19c.png)


```python
get_mask(segment_id=2)
```



```text
Visualizing mask for: sofa
```


![](media/d042c58222756e9958b9895c.png)


```python
get_mask(segment_id=3)
```



```text
Visualizing mask for: cat
```


![](media/16199471824a0e10672ab2dd.png)


```python
get_mask(segment_id=4)
```



```text
Visualizing mask for: remote
```


![](media/00ca7437ab295b3453217b2b.png)


```python

```

<!-- reading-navigation -->
[← Previous · Transposed convolution](transposed-conv.md) · [Contents](README.md) · [Next · Sequence Modeling with CTC — handwritten text and alignment →](sequence-modeling-with-ctc.md)
<!-- /reading-navigation -->
