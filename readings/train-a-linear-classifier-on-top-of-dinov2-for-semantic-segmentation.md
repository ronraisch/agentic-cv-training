<!-- reading-navigation -->
[← Previous · Self-supervised contrastive learning with SimCLR](uva-simclr.md) · [Contents](README.md) · [Next · Transposed convolution →](transposed-conv.md)
<!-- /reading-navigation -->

> [Reading index](README.md) · [Original](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/DINOv2/Train_a_linear_classifier_on_top_of_DINOv2_for_semantic_segmentation.ipynb) · [Pinned source](https://github.com/NielsRogge/Transformers-Tutorials/blob/be5b7d64998abf7adf2f943f22053437cd10f7b1/DINOv2/Train_a_linear_classifier_on_top_of_DINOv2_for_semantic_segmentation.ipynb)<br>
> Niels Rogge · MIT · [LICENSE](licenses/Transformers-Tutorials-LICENSE.txt)<br>
> Markdown edition. Formatting and resource links converted for this collection.

---

<a href="https://colab.research.google.com/github/NielsRogge/Transformers-Tutorials/blob/master/DINOv2/Train_a_linear_classifier_on_top_of_DINOv2_for_semantic_segmentation.ipynb" target="_parent"><img src="media/a590b05e22690c59d120ad56.svg" alt="Open In Colab"/></a>

# Linear probing of DINOv2 for semantic segmentation

In this notebook, we're going to train a linear classifier on top of a frozen [DINOv2](https://huggingface.co/docs/transformers/main/model_doc/dinov2) backbone for semantic segmentation (the task of predicting a semantic category for every pixel in an image). DINOv2 is a vision transformer trained in a self-supervised fashion on a highly curated dataset of 142 million images. At the time of writing, it provides one of the best **image features** (i.e. embeddings) which one can use for downstream tasks such as image classification, image segmentation and depth estimation. This makes DINOv2 one of the best **backbones** (i.e. the first building block you typically use in your pipeline) for computer vision tasks nowadays.

In their paper, the authors show that a decoder head as simple as a linear layer ([nn.Linear](https://pytorch.org/docs/stable/generated/torch.nn.Linear.html) in PyTorch) on top of it already beats existing state-of-the-art methods. Of course, using heavier, more complex decoder heads leads to even better performance. For instance, if you add a [Mask2Former](https://huggingface.co/docs/transformers/main/model_doc/mask2former) decoder head on top of DINOv2 as backbone for semantic segmentation, you get even better performance.

The figure below illustrates the idea; we're just going to train a linear transformation on top of a frozen DINOv2 backbone, which will convert the features (patch embeddings) to the logits (the unnormalized scores which neural networks output, indicating the model's predictions). In case of semantic segmentation, the logits will be of shape (batch_size, num_classes, height, width), as one predicts a class per pixel.

<img src="media/b04f024a1f0b5b64e675fcea.png"
alt="drawing" width="300"/>

* DINOv2 docs: https://huggingface.co/docs/transformers/main/model_doc/dinov2.

* DINOv2 blog post: https://dinov2.metademolab.com/.

Special thank you to the people in [this Github thread](https://github.com/facebookresearch/dinov2/issues/25) which inspired me to create this tutorial.


## Set-up environment

Let's start by installing our favorite libraries: 🤗 Transformers and 🤗 Datasets. We install Transformers from source since the model is brand new at the time of writing.


```python
!pip install -q git+https://github.com/huggingface/transformers.git datasets
```



```text
  Installing build dependencies ... [?25l[?25hdone
  Getting requirements to build wheel ... [?25l[?25hdone
  Preparing metadata (pyproject.toml) ... [?25l[?25hdone
```


We'll also use 🤗 Evaluate to calculate metrics.


```python
!pip install -q evaluate
```


## Load dataset

Next, let's load an image segmentation dataset. In this case, we'll use the [FoodSeg](https://huggingface.co/datasets/EduardoPacheco/FoodSeg103) dataset.

Want to use your own custom dataset? [Here](https://github.com/huggingface/transformers/tree/main/examples/pytorch/semantic-segmentation#note-on-custom-data)'s a guide regarding turning it into a 🤗 dataset (and you could potentially upload it to the hub as a public/private repo).


```python
from datasets import load_dataset

dataset = load_dataset("EduardoPacheco/FoodSeg103")
```


Let's take a look at the dataset in more detail. It has a train and validation split:


```python
dataset
```



```text
DatasetDict({
    train: Dataset({
        features: ['image', 'label'],
        num_rows: 4983
    })
    validation: Dataset({
        features: ['image', 'label'],
        num_rows: 2135
    })
})
```


Let's take a look at the first training example:


```python
example = dataset["train"][0]
image = example["image"]
image
```


![](media/a3a8f6f89bfaa2871e244300.png)


```python
segmentation_map = example["label"]
segmentation_map
```


![](media/00c62ef7524e5579be1f058a.png)

In case of semantic segmentation, every pixel is labeled with a certain class. 0 is the "background" class.


```python
import numpy as np

segmentation_map = np.array(segmentation_map)
segmentation_map
```



```text
array([[90, 90, 90, ...,  0,  0,  0],
       [90, 90, 90, ...,  0,  0,  0],
       [90, 90, 90, ...,  0,  0,  0],
       ...,
       [ 0, 48, 48, ...,  0,  0,  0],
       [ 0, 48, 48, ...,  0,  0,  0],
       [ 0, 48, 48, ...,  0,  0,  0]], dtype=uint8)
```


Let's load the mappings between integers and their classes (I got that from the [dataset card](https://huggingface.co/datasets/EduardoPacheco/FoodSeg103#data-categories) and asked an LLM to turn it into a dictionary).


```python
id2label = {
    0: "background",
    1: "candy",
    2: "egg tart",
    3: "french fries",
    4: "chocolate",
    5: "biscuit",
    6: "popcorn",
    7: "pudding",
    8: "ice cream",
    9: "cheese butter",
    10: "cake",
    11: "wine",
    12: "milkshake",
    13: "coffee",
    14: "juice",
    15: "milk",
    16: "tea",
    17: "almond",
    18: "red beans",
    19: "cashew",
    20: "dried cranberries",
    21: "soy",
    22: "walnut",
    23: "peanut",
    24: "egg",
    25: "apple",
    26: "date",
    27: "apricot",
    28: "avocado",
    29: "banana",
    30: "strawberry",
    31: "cherry",
    32: "blueberry",
    33: "raspberry",
    34: "mango",
    35: "olives",
    36: "peach",
    37: "lemon",
    38: "pear",
    39: "fig",
    40: "pineapple",
    41: "grape",
    42: "kiwi",
    43: "melon",
    44: "orange",
    45: "watermelon",
    46: "steak",
    47: "pork",
    48: "chicken duck",
    49: "sausage",
    50: "fried meat",
    51: "lamb",
    52: "sauce",
    53: "crab",
    54: "fish",
    55: "shellfish",
    56: "shrimp",
    57: "soup",
    58: "bread",
    59: "corn",
    60: "hamburg",
    61: "pizza",
    62: "hanamaki baozi",
    63: "wonton dumplings",
    64: "pasta",
    65: "noodles",
    66: "rice",
    67: "pie",
    68: "tofu",
    69: "eggplant",
    70: "potato",
    71: "garlic",
    72: "cauliflower",
    73: "tomato",
    74: "kelp",
    75: "seaweed",
    76: "spring onion",
    77: "rape",
    78: "ginger",
    79: "okra",
    80: "lettuce",
    81: "pumpkin",
    82: "cucumber",
    83: "white radish",
    84: "carrot",
    85: "asparagus",
    86: "bamboo shoots",
    87: "broccoli",
    88: "celery stick",
    89: "cilantro mint",
    90: "snow peas",
    91: "cabbage",
    92: "bean sprouts",
    93: "onion",
    94: "pepper",
    95: "green beans",
    96: "French beans",
    97: "king oyster mushroom",
    98: "shiitake",
    99: "enoki mushroom",
    100: "oyster mushroom",
    101: "white button mushroom",
    102: "salad",
    103: "other ingredients"
}
```



```python
print(id2label)
```



```text
{0: 'background', 1: 'candy', 2: 'egg tart', 3: 'french fries', 4: 'chocolate', 5: 'biscuit', 6: 'popcorn', 7: 'pudding', 8: 'ice cream', 9: 'cheese butter', 10: 'cake', 11: 'wine', 12: 'milkshake', 13: 'coffee', 14: 'juice', 15: 'milk', 16: 'tea', 17: 'almond', 18: 'red beans', 19: 'cashew', 20: 'dried cranberries', 21: 'soy', 22: 'walnut', 23: 'peanut', 24: 'egg', 25: 'apple', 26: 'date', 27: 'apricot', 28: 'avocado', 29: 'banana', 30: 'strawberry', 31: 'cherry', 32: 'blueberry', 33: 'raspberry', 34: 'mango', 35: 'olives', 36: 'peach', 37: 'lemon', 38: 'pear', 39: 'fig', 40: 'pineapple', 41: 'grape', 42: 'kiwi', 43: 'melon', 44: 'orange', 45: 'watermelon', 46: 'steak', 47: 'pork', 48: 'chicken duck', 49: 'sausage', 50: 'fried meat', 51: 'lamb', 52: 'sauce', 53: 'crab', 54: 'fish', 55: 'shellfish', 56: 'shrimp', 57: 'soup', 58: 'bread', 59: 'corn', 60: 'hamburg', 61: 'pizza', 62: 'hanamaki baozi', 63: 'wonton dumplings', 64: 'pasta', 65: 'noodles', 66: 'rice', 67: 'pie', 68: 'tofu', 69: 'eggplant', 70: 'potato', 71: 'garlic', 72: 'cauliflower', 73: 'tomato', 74: 'kelp', 75: 'seaweed', 76: 'spring onion', 77: 'rape', 78: 'ginger', 79: 'okra', 80: 'lettuce', 81: 'pumpkin', 82: 'cucumber', 83: 'white radish', 84: 'carrot', 85: 'asparagus', 86: 'bamboo shoots', 87: 'broccoli', 88: 'celery stick', 89: 'cilantro mint', 90: 'snow peas', 91: 'cabbage', 92: 'bean sprouts', 93: 'onion', 94: 'pepper', 95: 'green beans', 96: 'French beans', 97: 'king oyster mushroom', 98: 'shiitake', 99: 'enoki mushroom', 100: 'oyster mushroom', 101: 'white button mushroom', 102: 'salad', 103: 'other ingredients'}
```


We can visualize the segmentation map on top of the image, like so:


```python
import numpy as np
import matplotlib.pyplot as plt

# map every class to a random color
id2color = {k: list(np.random.choice(range(256), size=3)) for k,v in id2label.items()}

def visualize_map(image, segmentation_map):
    color_seg = np.zeros((segmentation_map.shape[0], segmentation_map.shape[1], 3), dtype=np.uint8) # height, width, 3
    for label, color in id2color.items():
        color_seg[segmentation_map == label, :] = color

    # Show image + mask
    img = np.array(image) * 0.5 + color_seg * 0.5
    img = img.astype(np.uint8)

    plt.figure(figsize=(15, 10))
    plt.imshow(img)
    plt.show()

visualize_map(image, segmentation_map)
```


![](media/a22b2b6b189c15564352bf47.png)

## Create PyTorch dataset

We create a regular PyTorch dataset, which prepares the examples for the model. We augment the training images by random resizing and cropping them to a fixed resolution (448x448), and normalize the color channels. This way, all our training images will have the same fixed resolution. Here we use the [Albumentations](https://albumentations.ai/) library for that purpose, but note that one can also use other libraries like Torchvision or Kornia.

 Note that the model will expect `pixel_values` of shape (batch_size, num_channels, height, width) as input. As Albumentations works on NumPy arrays (which uses a channels-last format), we make sure that the channels are first. The `labels` which the model also expects are of shape (batch_size, height, width) and indicate the ground truth label per pixel, for every example in the batch.


```python
from torch.utils.data import Dataset
import torch

class SegmentationDataset(Dataset):
  def __init__(self, dataset, transform):
    self.dataset = dataset
    self.transform = transform

  def __len__(self):
    return len(self.dataset)

  def __getitem__(self, idx):
    item = self.dataset[idx]
    original_image = np.array(item["image"])
    original_segmentation_map = np.array(item["label"])

    transformed = self.transform(image=original_image, mask=original_segmentation_map)
    image, target = torch.tensor(transformed['image']), torch.LongTensor(transformed['mask'])

    # convert to C, H, W
    image = image.permute(2,0,1)

    return image, target, original_image, original_segmentation_map
```


Let's create the training and validation datasets (note that we only randomly crop for training images).


```python
import albumentations as A

ADE_MEAN = np.array([123.675, 116.280, 103.530]) / 255
ADE_STD = np.array([58.395, 57.120, 57.375]) / 255

train_transform = A.Compose([
    # hadded an issue with an image being too small to crop, PadIfNeeded didn't help...
    # if anyone knows why this is happening I'm happy to read why
    # A.PadIfNeeded(min_height=448, min_width=448),
    # A.RandomResizedCrop(height=448, width=448),
    A.Resize(width=448, height=448),
    A.HorizontalFlip(p=0.5),
    A.Normalize(mean=ADE_MEAN, std=ADE_STD),
])

val_transform = A.Compose([
    A.Resize(width=448, height=448),
    A.Normalize(mean=ADE_MEAN, std=ADE_STD),

])

train_dataset = SegmentationDataset(dataset["train"], transform=train_transform)
val_dataset = SegmentationDataset(dataset["validation"], transform=val_transform)
```



```python
pixel_values, target, original_image, original_segmentation_map = train_dataset[3]
print(pixel_values.shape)
print(target.shape)
```



```text
torch.Size([3, 448, 448])
torch.Size([448, 448])
```



```python
from PIL import Image

Image.fromarray(original_image)
```


![](media/cd8166521efbb91cc7f13dc3.png)


```python
[id2label[id] for id in np.unique(original_segmentation_map).tolist()]
```



```text
['background', 'chicken duck', 'carrot', 'asparagus', 'broccoli']
```


## Create PyTorch dataloaders

Next, we create PyTorch dataloaders, which allow us to get batches of data (as neural networks are trained on batches using stochastic gradient descent or SGD). We just stack the various images and labels along a new batch dimension.


```python
from torch.utils.data import DataLoader

def collate_fn(inputs):
    batch = dict()
    batch["pixel_values"] = torch.stack([i[0] for i in inputs], dim=0)
    batch["labels"] = torch.stack([i[1] for i in inputs], dim=0)
    batch["original_images"] = [i[2] for i in inputs]
    batch["original_segmentation_maps"] = [i[3] for i in inputs]

    return batch

train_dataloader = DataLoader(train_dataset, batch_size=2, shuffle=True, collate_fn=collate_fn)
val_dataloader = DataLoader(val_dataset, batch_size=2, shuffle=False, collate_fn=collate_fn)
```


Let's check a batch:


```python
batch = next(iter(train_dataloader))
for k,v in batch.items():
  if isinstance(v,torch.Tensor):
    print(k,v.shape)
```



```text
pixel_values torch.Size([2, 3, 448, 448])
labels torch.Size([2, 448, 448])
```


Note that the pixel values are float32 tensors, whereas the labels are long tensors:


```python
batch["pixel_values"].dtype
```



```text
torch.float32
```



```python
batch["labels"].dtype
```



```text
torch.int64
```



```python
from PIL import Image

unnormalized_image = (batch["pixel_values"][0].numpy() * np.array(ADE_STD)[:, None, None]) + np.array(ADE_MEAN)[:, None, None]
unnormalized_image = (unnormalized_image * 255).astype(np.uint8)
unnormalized_image = np.moveaxis(unnormalized_image, 0, -1)
unnormalized_image = Image.fromarray(unnormalized_image)
unnormalized_image
```


![](media/45599ec91ae5f34f90cb72e5.png)


```python
[id2label[id] for id in torch.unique(batch["labels"][0]).tolist()]
```



```text
['background', 'potato', 'spring onion', 'carrot', 'celery stick', 'pepper']
```



```python
visualize_map(unnormalized_image, batch["labels"][0].numpy())
```


![](media/17d7f2d3814f55f351d99e10.png)

## Define model

Next, we define the model, which consists of DINOv2 as backbone + a linear classifier on top. DINOv2 is a regular vision transformer, hence it outputs "patch embeddings", meaning an embedding vector for each image patch. Since we use an image resolution of 448 pixels, and we use a DINOv2 model that has a patch resolution of 14 as seen [here](https://huggingface.co/facebook/dinov2-base/blob/main/config.json#L19), we get (448/14)**2 = 1024 patches out. So the model outputs a tensor of shape (batch_size, number of patches, hidden_size) = (batch_size, 1024, 768) for a batch of images (the model has a hidden size - also called embedding dimension - of 768 as seen [here](https://huggingface.co/facebook/dinov2-base/blob/main/config.json#L9)).

Next, we reshape this tensor to become (batch_size, 32, 32, 768), after which we apply the linear layer (below implemented as a Conv2D layer - which is equivalent to a linear transformation when you employ a kernel size of 1x1). This conv2D layer converts the patch embeddings into a logits tensor of shape (batch_size, num_labels, height, width) - which is what we need for semantic segmentation. This tensor contains scores as predicted by the model for all of the classes, for each pixel, for every example in the batch.


```python
import torch
from transformers import Dinov2Model, Dinov2PreTrainedModel
from transformers.modeling_outputs import SemanticSegmenterOutput

class LinearClassifier(torch.nn.Module):
    def __init__(self, in_channels, tokenW=32, tokenH=32, num_labels=1):
        super(LinearClassifier, self).__init__()

        self.in_channels = in_channels
        self.width = tokenW
        self.height = tokenH
        self.classifier = torch.nn.Conv2d(in_channels, num_labels, (1,1))

    def forward(self, embeddings):
        embeddings = embeddings.reshape(-1, self.height, self.width, self.in_channels)
        embeddings = embeddings.permute(0,3,1,2)

        return self.classifier(embeddings)


class Dinov2ForSemanticSegmentation(Dinov2PreTrainedModel):
  def __init__(self, config):
    super().__init__(config)

    self.dinov2 = Dinov2Model(config)
    self.classifier = LinearClassifier(config.hidden_size, 32, 32, config.num_labels)

  def forward(self, pixel_values, output_hidden_states=False, output_attentions=False, labels=None):
    # use frozen features
    outputs = self.dinov2(pixel_values,
                            output_hidden_states=output_hidden_states,
                            output_attentions=output_attentions)
    # get the patch embeddings - so we exclude the CLS token
    patch_embeddings = outputs.last_hidden_state[:,1:,:]

    # convert to logits and upsample to the size of the pixel values
    logits = self.classifier(patch_embeddings)
    logits = torch.nn.functional.interpolate(logits, size=pixel_values.shape[2:], mode="bilinear", align_corners=False)

    loss = None
    if labels is not None:
      # important: we're going to use 0 here as ignore index instead of the default -100
      # as we don't want the model to learn to predict background
      loss_fct = torch.nn.CrossEntropyLoss(ignore_index=0)
      loss = loss_fct(logits.squeeze(), labels.squeeze())

    return SemanticSegmenterOutput(
        loss=loss,
        logits=logits,
        hidden_states=outputs.hidden_states,
        attentions=outputs.attentions,
    )
```


We can instantiate the model as follows:


```python
model = Dinov2ForSemanticSegmentation.from_pretrained("facebook/dinov2-base", id2label=id2label, num_labels=len(id2label))
```



```text
Some weights of Dinov2ForSemanticSegmentation were not initialized from the model checkpoint at facebook/dinov2-base and are newly initialized: ['classifier.classifier.bias', 'classifier.classifier.weight']
You should probably TRAIN this model on a down-stream task to be able to use it for predictions and inference.
```


Important: we don't want to train the DINOv2 backbone, only the linear classification head. Hence we don't want to track any gradients for the backbone parameters. This will greatly save us in terms of memory used:


```python
for name, param in model.named_parameters():
  if name.startswith("dinov2"):
    param.requires_grad = False
```


Let's perform a forward pass on a random batch, to verify the shape of the logits, verify we can calculate a loss:


```python
outputs = model(pixel_values=batch["pixel_values"], labels=batch["labels"])
print(outputs.logits.shape)
print(outputs.loss)
```



```text
tensor(4.6247, grad_fn=<NllLoss2DBackward0>)
```


As can be seen, the logits are of shape (batch_size, num_labels, height, width). We can then just take the highest logit (score) for each pixel as the model's prediction.

## Train the model

We'll train the model in regular PyTorch fashion. We also use the mIoU (mean Intersection-over-Union) metric to evaluate the performance during training.

Note that I made this entire notebook just for demo purposes, I haven't done any hyperparameter tuning, so feel free to improve. You can also of course use other training frameworks (like the 🤗 Trainer, PyTorch Lightning, 🤗 Accelerate, ...).


```python
import evaluate

metric = evaluate.load("mean_iou")
```



```python
from torch.optim import AdamW
from tqdm.auto import tqdm

# training hyperparameters
# NOTE: I've just put some random ones here, not optimized at all
# feel free to experiment, see also DINOv2 paper
learning_rate = 5e-5
epochs = 10

optimizer = AdamW(model.parameters(), lr=learning_rate)

# put model on GPU (set runtime to GPU in Google Colab)
device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

# put model in training mode
model.train()

for epoch in range(epochs):
  print("Epoch:", epoch)
  for idx, batch in enumerate(tqdm(train_dataloader)):
      pixel_values = batch["pixel_values"].to(device)
      labels = batch["labels"].to(device)

      # forward pass
      outputs = model(pixel_values, labels=labels)
      loss = outputs.loss

      loss.backward()
      optimizer.step()

      # zero the parameter gradients
      optimizer.zero_grad()

      # evaluate
      with torch.no_grad():
        predicted = outputs.logits.argmax(dim=1)

        # note that the metric expects predictions + labels as numpy arrays
        metric.add_batch(predictions=predicted.detach().cpu().numpy(), references=labels.detach().cpu().numpy())

      # let's print loss and metrics every 100 batches
      if idx % 100 == 0:
        metrics = metric.compute(num_labels=len(id2label),
                                ignore_index=0,
                                reduce_labels=False,
        )

        print("Loss:", loss.item())
        print("Mean_iou:", metrics["mean_iou"])
        print("Mean accuracy:", metrics["mean_accuracy"])
```



```text
Epoch: 0
```



```text
  0%|          | 0/2492 [00:00<?, ?it/s]
```



```text
/root/.cache/huggingface/modules/evaluate_modules/metrics/evaluate-metric--mean_iou/08bc20f4f895f3caf75fb9e3fada1404bded3c3265243d05327cbb3b9326ffe9/mean_iou.py:259: RuntimeWarning: invalid value encountered in true_divide
  iou = total_area_intersect / total_area_union
/root/.cache/huggingface/modules/evaluate_modules/metrics/evaluate-metric--mean_iou/08bc20f4f895f3caf75fb9e3fada1404bded3c3265243d05327cbb3b9326ffe9/mean_iou.py:260: RuntimeWarning: invalid value encountered in true_divide
  acc = total_area_intersect / total_area_label
```



```text
Loss: 4.886131763458252
Mean_iou: 0.00022188952131659912
Mean accuracy: 0.00302525528388185
Loss: 4.189119338989258
Mean_iou: 0.009815084992992124
Mean accuracy: 0.027417136178874223
Loss: 4.164731502532959
Mean_iou: 0.028411475117498402
Mean accuracy: 0.06341654045527846
Loss: 4.860877990722656
Mean_iou: 0.05578836708006754
Mean accuracy: 0.11044033146569923
Loss: 2.841268301010132
Mean_iou: 0.07721717491289505
Mean accuracy: 0.13978769895680307
Loss: 3.0770111083984375
Mean_iou: 0.10098074095986688
Mean accuracy: 0.17003885767121954
Loss: 3.3035318851470947
Mean_iou: 0.12630949205457379
Mean accuracy: 0.21455216134335703
Loss: 1.4820280075073242
Mean_iou: 0.16332207645907196
Mean accuracy: 0.25791194781819465
Loss: 1.2521040439605713
Mean_iou: 0.15960247138119893
Mean accuracy: 0.24238266167563172
Loss: 1.5797842741012573
Mean_iou: 0.20142719733603773
Mean accuracy: 0.3060380915951182
```



```text
---------------------------------------------------------------------------
KeyboardInterrupt                         Traceback (most recent call last)
<ipython-input-102-c5ede5803258> in <cell line: 19>()
     38 
     39         # note that the metric expects predictions + labels as numpy arrays
---> 40         metric.add_batch(predictions=predicted.detach().cpu().numpy(), references=labels.detach().cpu().numpy())
     41 
     42       # let's print loss and metrics every 100 batches

/usr/local/lib/python3.10/dist-packages/evaluate/module.py in add_batch(self, predictions, references, **kwargs)
    484                 if len(column) > 0:
    485                     self._enforce_nested_string_type(self.selected_feature_format[key], column[0])
--> 486             batch = self.selected_feature_format.encode_batch(batch)
    487             self.writer.write_batch(batch)
    488         except (pa.ArrowInvalid, TypeError):

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in encode_batch(self, batch)
   1883         for key, column in batch.items():
   1884             column = cast_to_python_objects(column)
-> 1885             encoded_batch[key] = [encode_nested_example(self[key], obj) for obj in column]
   1886         return encoded_batch
   1887 

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in <listcomp>(.0)
   1883         for key, column in batch.items():
   1884             column = cast_to_python_objects(column)
-> 1885             encoded_batch[key] = [encode_nested_example(self[key], obj) for obj in column]
   1886         return encoded_batch
   1887 

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in encode_nested_example(schema, obj, level)
   1277                     or encode_nested_example(schema.feature, first_elmt, level=level + 1) != first_elmt
   1278                 ):
-> 1279                     return [encode_nested_example(schema.feature, o, level=level + 1) for o in obj]
   1280             return list(obj)
   1281     # Object with special encoding:

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in <listcomp>(.0)
   1277                     or encode_nested_example(schema.feature, first_elmt, level=level + 1) != first_elmt
   1278                 ):
-> 1279                     return [encode_nested_example(schema.feature, o, level=level + 1) for o in obj]
   1280             return list(obj)
   1281     # Object with special encoding:

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in encode_nested_example(schema, obj, level)
   1277                     or encode_nested_example(schema.feature, first_elmt, level=level + 1) != first_elmt
   1278                 ):
-> 1279                     return [encode_nested_example(schema.feature, o, level=level + 1) for o in obj]
   1280             return list(obj)
   1281     # Object with special encoding:

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in <listcomp>(.0)
   1277                     or encode_nested_example(schema.feature, first_elmt, level=level + 1) != first_elmt
   1278                 ):
-> 1279                     return [encode_nested_example(schema.feature, o, level=level + 1) for o in obj]
   1280             return list(obj)
   1281     # Object with special encoding:

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in encode_nested_example(schema, obj, level)
   1282     # ClassLabel will convert from string to int, TranslationVariableLanguages does some checks
   1283     elif isinstance(schema, (Audio, Image, ClassLabel, TranslationVariableLanguages, Value, _ArrayXD)):
-> 1284         return schema.encode_example(obj) if obj is not None else None
   1285     # Other object should be directly convertible to a native Arrow type (like Translation and Translation)
   1286     return obj

/usr/local/lib/python3.10/dist-packages/datasets/features/features.py in encode_example(self, value)
    508 
    509     def encode_example(self, value):
--> 510         if pa.types.is_boolean(self.pa_type):
    511             return bool(value)
    512         elif pa.types.is_integer(self.pa_type):

/usr/local/lib/python3.10/dist-packages/pyarrow/types.py in is_boolean(t)
     55 
     56 
---> 57 def is_boolean(t):
     58     """
     59     Return True if value is an instance of a boolean type.

KeyboardInterrupt: 
```


## Inference

Once we've trained a model, we can perform inference on new images as follows:


```python
from PIL import Image

test_image = dataset["validation"][0]["image"]
test_image
```


![](media/7b4ce82b37e801571f80040c.png)


```python
pixel_values = val_transform(image=np.array(test_image))["image"]
pixel_values = torch.tensor(pixel_values)
pixel_values = pixel_values.permute(2,0,1).unsqueeze(0) # convert to (batch_size, num_channels, height, width)
print(pixel_values.shape)
```



```text
torch.Size([1, 3, 448, 448])
```



```python
# forward pass
with torch.no_grad():
  outputs = model(pixel_values.to(device))
```



```python
upsampled_logits = torch.nn.functional.interpolate(outputs.logits,
                                                   size=test_image.size[::-1],
                                                   mode="bilinear", align_corners=False)
predicted_map = upsampled_logits.argmax(dim=1)
```



```python
visualize_map(test_image, predicted_map.squeeze().cpu())
```


![](media/363064130a1412a500741e0d.png)

This is just an illustrative example (I barely trained the model) but you can clearly see that training is working :) the model is able to segment the rice and sausages properly already on an unseen image.


```python

```

<!-- reading-navigation -->
[← Previous · Self-supervised contrastive learning with SimCLR](uva-simclr.md) · [Contents](README.md) · [Next · Transposed convolution →](transposed-conv.md)
<!-- /reading-navigation -->
