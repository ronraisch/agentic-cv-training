<!-- reading-navigation -->
[Open full HTML edition](grad-cam.html) · [← Previous · Image classification via fine-tuning with EfficientNet](image-classification-efficientnet-fine-tuning.md) · [Contents](README.md) · [Next · May the best explanation win →](cam-metrics.md)
> Recommended first · [Read the illustrated walkthrough](grad-cam.html)
<!-- /reading-navigation -->

> [Reading index](README.md) · [Original](https://keras.io/examples/vision/grad_cam/) · [Pinned source](https://github.com/keras-team/keras-io/blob/7efe982e0ff7b1463a04a31eed19fce3e87515ee/examples/vision/md/grad_cam.md)<br>
> fchollet · Apache-2.0 · [LICENSE](licenses/keras-examples-LICENSE.txt)<br>
> Markdown edition. Formatting and resource links converted for this collection.

---

# Grad-CAM class activation visualization

**Author:** [fchollet](https://twitter.com/fchollet)<br>
**Date created:** 2020/04/26<br>
**Last modified:** 2021/03/07<br>
**Description:** How to obtain a class activation heatmap for an image classification model.


<img class="k-inline-icon" src="media/cfee1354feec8bc270d55809.ico"/> [**View in Colab**](https://colab.research.google.com/github/keras-team/keras-io/blob/master/examples/vision/ipynb/grad_cam.ipynb)  <span class="k-dot">•</span><img class="k-inline-icon" src="media/2ee43237d196100210f1786e.ico"/> [**GitHub source**](https://github.com/keras-team/keras-io/blob/master/examples/vision/grad_cam.py)



Adapted from Deep Learning with Python (2017).

---
## Setup


Keep the classifier in evaluation mode and allow gradients for this forward pass.

---
## Configurable parameters

You can change these to another model.

To get the values for `last_conv_layer_name` use `model.summary()`
to see the names of all layers in the model.


Choose one class logit and a spatial layer before global pooling. Match the image scale to the pretrained classifier.


    
![jpeg](media/51f9c798db2cbff325032496.jpg)
    


---
## The Grad-CAM algorithm


Average the gradient of the chosen score over spatial positions in each channel. Weight the feature maps by those averages, sum the channels, and keep positive responses.

---
## Let's test-drive it


For the first image, predict the class and inspect the heatmap before blending it with the photograph.


```
 1/1 ━━━━━━━━━━━━━━━━━━━━ 3s 3s/step

Predicted: [('n02504458', 'African_elephant', 9.860664)]

```


    
![png](media/dcef18b296a7b577e7b27238.png)
    


---
## Create a superimposed visualization


Resize the map to the original image grid, then blend it with the photograph. The color scale is relative to this map.


    
![jpeg](media/985911b53dbc819422c85ba1.jpg)
    


---
## Let's try another image

We will see how the grad cam explains the model's outputs for a multi-label image. Let's
try an image with a cat and a dog together, and see how the grad cam behaves.


Keep the same photograph for the next two maps. Only the class score changes.


    
![jpeg](media/9d9e5701950b4edbce73d8cd.jpg)
    



```
 1/1 ━━━━━━━━━━━━━━━━━━━━ 0s 11ms/step
Predicted: [('n02112137', 'chow', 4.610808), ('n02124075', 'Egyptian_cat', 4.3835773)]

```


We generate class activation heatmap for "chow," the class index is 260


Use the first class score to weight the channels.


    
![jpeg](media/781fed1db72eb6f898e1bfc9.jpg)
    


We generate class activation heatmap for "egyptian cat," the class index is 285


Repeat for the second class. Which region changed and which stayed bright?


    
![jpeg](media/c79d00d5d8cc00cc7ee296cf.jpg)
    


---
## Relevant Chapters from Deep Learning with Python
- [Chapter 10: Interpreting what ConvNets learn](https://deeplearningwithpython.io/chapters/chapter10_interpreting-what-convnets-learn)

<!-- reading-navigation -->
[Open full HTML edition](grad-cam.html) · [← Previous · Image classification via fine-tuning with EfficientNet](image-classification-efficientnet-fine-tuning.md) · [Contents](README.md) · [Next · May the best explanation win →](cam-metrics.md)
<!-- /reading-navigation -->
