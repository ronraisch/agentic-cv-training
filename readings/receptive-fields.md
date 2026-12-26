<!-- reading-navigation -->
[Open full HTML edition](receptive-fields.html) · [← Previous · Pooling](pooling.html) · [Contents](README.md) · [Next · Masked convolutions and receptive fields →](visual-receptive-field.html)
<!-- /reading-navigation -->

> [Reading index](README.md) · [Original](https://distill.pub/2019/computing-receptive-fields/) · [Snapshot hash](checksums.json)<br>
> André Araujo, Wade Norris and Jack Sim · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)<br>
> Offline Markdown edition with local images, static interactions and adjusted formatting.

---

# Computing Receptive Fields of Convolutional Neural Networks

> Course exercise · [Compare the influence of the centre and corner pixels](../docs/reading/dl-cnns.md#pixel-paths) before reading the derivation. The final paragraph returns to effective receptive fields.

While deep neural networks have overwhelmingly established state-of-the-art results in many artificial intelligence problems, they can still be difficult to develop and debug. Recent research on deep learning understanding has focused on feature visualization [\[erhan2009visualizing, zeiler2014visualizing\]](https://distill.pub/2019/computing-receptive-fields/#references), theoretical guarantees [\[haeffele2017global, chizat2018onthe\]](https://distill.pub/2019/computing-receptive-fields/#references), model interpretability [\[zhou2015object, zhou2018interpreting\]](https://distill.pub/2019/computing-receptive-fields/#references), and generalization [\[neyshabur2014insearch, zhang2017understanding\]](https://distill.pub/2019/computing-receptive-fields/#references).

In this work, we analyze deep neural networks from a complementary perspective, focusing on convolutional models. We are interested in understanding the extent to which input signals may affect output features, and mapping features at any part of the network to the region in the input that produces them. The key parameter to associate an output feature to an input region is the *receptive field* of the convolutional network, which is defined as the size of the region in the input that produces the feature.

As our first contribution, we present a mathematical derivation and an efficient algorithm to compute receptive fields of modern convolutional neural networks. Previous work [\[hien2017aguide, le2017what\]](https://distill.pub/2019/computing-receptive-fields/#references) discussed receptive field computation for simple convolutional networks where there is a single path from the input to the output, providing recurrence equations that apply to this case. In this work, we revisit these derivations to obtain a closed-form expression for receptive field computation in the single-path case. Furthermore, we extend receptive field computation to modern convolutional networks where there may be multiple paths from the input to the output. To the best of our knowledge, this is the first exposition of receptive field computation for such recent convolutional architectures.

Today, receptive field computations are needed in a variety of applications. For example, for the computer vision task of object detection, it is important to represent objects at multiple scales in order to recognize small and large instances; understanding a convolutional feature’s span is often required for that goal (e.g., if the receptive field of the network is small, it may not be able to recognize large objects). However, these computations are often done by hand, which is both tedious and error-prone. This is because there are no libraries to compute these parameters automatically. As our second contribution, we fill the void by introducing an [open-source library](https://github.com/google-research/receptive_field) which handily performs the computations described here. The library is integrated into the Tensorflow codebase and can be easily employed to analyze a variety of models, as presented in this article.

We expect these derivations and open-source code to improve the understanding of complex deep learning models, leading to more productive machine learning research.

## Overview of the article

We consider fully-convolutional neural networks, and derive their receptive field size and receptive field locations for output features with respect to the input signal. While the derivations presented here are general enough for any type of signal used at the input of convolutional neural networks, we use images as a running example, referring to modern computer vision architectures when appropriate.

First, we derive closed-form expressions when the network has a single path from input to output (as in AlexNet [\[krizhevsky2012imagenet\]](https://distill.pub/2019/computing-receptive-fields/#references) or VGG [\[simonyan2015very\]](https://distill.pub/2019/computing-receptive-fields/#references)). Then, we discuss the more general case of arbitrary computation graphs with multiple paths from the input to the output (as in ResNet [\[he2016deep\]](https://distill.pub/2019/computing-receptive-fields/#references) or Inception [\[szegedy2016inception\]](https://distill.pub/2019/computing-receptive-fields/#references)). We consider potential alignment issues that arise in this context, and explain an algorithm to compute the receptive field size and locations.

Finally, we analyze the receptive fields of modern convolutional neural networks, showcasing results obtained using our open-source library.

## Problem setup

Consider a fully-convolutional network (FCN) with $`L`$ layers, $`l = 1,2,\ldots ,L`$. Define feature map $`f_l \in R^{h_l\times w_l\times d_l}`$ to denote the output of the $`l`$-th layer, with height $`h_l`$, width $`w_l`$ and depth $`d_l`$. We denote the input image by $`f_0`$. The final output feature map corresponds to $`f_{L}`$.

To simplify the presentation, the derivations presented in this document consider $`1`$-dimensional input signals and feature maps. For higher-dimensional signals (e.g., $`2`$D images), the derivations can be applied to each dimension independently. Similarly, the figures depict $`1`$-dimensional depth, since this does not affect the receptive field computation.

Each layer $`l`$’s spatial configuration is parameterized by 4 variables, as illustrated in the following figure:

- $`k_l`$: kernel size (positive integer)
- $`s_l`$: stride (positive integer)
- $`p_l`$: padding applied to the left side of the input feature map (non-negative integer) ( A more general definition of padding may also be considered: negative padding, interpreted as cropping, can be used in our derivations without any changes. In order to make the article more concise, our presentation focuses solely on non-negative padding. )
- $`q_l`$: padding applied to the right side of the input feature map (non-negative integer)

![Receptive field illustration 1](media/ca602c7c4220de54384fe845.png)

We consider layers whose output features depend locally on input features: e.g., convolution, pooling, or elementwise operations such as non-linearities, addition and filter concatenation. These are commonly used in state-of-the-art networks. We define elementwise operations to have a “kernel size” of $`1`$, since each output feature depends on a single location of the input feature maps.

Our notation is further illustrated with the simple network below. In this case, $`L=4`$ and the model consists of a convolution, followed by ReLU, a second convolution and max-pooling. ( We adopt the convention where the first output feature for each layer is computed by placing the kernel on the left-most position of the input, including padding. This convention is adopted by all major deep learning libraries. )

![Receptive field illustration 2](media/c5fb87cff6f27351d27d0a1e.png)

## Single-path networks

In this section, we compute recurrence and closed-form expressions for fully-convolutional networks with a single path from input to output (e.g., AlexNet [\[krizhevsky2012imagenet\]](https://distill.pub/2019/computing-receptive-fields/#references) or VGG [\[simonyan2015very\]](https://distill.pub/2019/computing-receptive-fields/#references)).

### Computing receptive field size

Define $`r_l`$ as the receptive field size of the final output feature map $`f_{L}`$, with respect to feature map $`f_l`$. In other words, $`r_l`$ corresponds to the number of features in feature map $`f_l`$ which contribute to generate one feature in $`f_{L}`$. Note that $`r_{L}=1`$.

As a simple example, consider layer $`L`$, which takes features $`f_{L-1}`$ as input, and generates $`f_{L}`$ as output. Here is an illustration:

![Receptive field illustration 3](media/fc9544fdafcad2fc9179385f.png)

It is easy to see that $`k_{L}`$ features from $`f_{L-1}`$ can influence one feature from $`f_{L}`$, since each feature from $`f_{L}`$ is directly connected to $`k_{L}`$ features from $`f_{L-1}`$. So, $`r_{L-1} = k_{L}`$.

Now, consider the more general case where we know $`r_{l}`$ and want to compute $`r_{l-1}`$. Each feature $`f_{l}`$ is connected to $`k_{l}`$ features from $`f_{l-1}`$.

First, consider the situation where $`k_l=1`$: in this case, the $`r_{l}`$ features in $`f_{l}`$ will cover $`r_{l-1}=s_l\cdot r_{l} - (s_l - 1)`$ features in in $`f_{l-1}`$. This is illustrated in the figure below, where $`r_{l}=2`$ (highlighted in red). The first term $`s_l \cdot r_{l}`$ (green) covers the entire region where the features come from, but it will cover $`s_l - 1`$ too many features (purple), which is why it needs to be deducted. ( As in the illustration below, note that, in some cases, the receptive field region may contain “holes”, i.e., some of the input features may be unused for a given layer. )

![Receptive field illustration 4](media/8a2089c22b305201b1c876b5.png)

For the case where $`k_l > 1`$, we just need to add $`k_l-1`$ features, which will cover those from the left and the right of the region. For example, if we use a kernel size of $`5`$ ($`k_l=5`$), there would be $`2`$ extra features used on each side, adding $`4`$ in total. If $`k_l`$ is even, this works as well, since the left and right padding will add to $`k_l-1`$. ( Due to border effects, note that the size of the region in the original image which is used to compute each output feature may be different. This happens if padding is used, in which case the receptive field for border features includes the padded region. Later in the article, we discuss how to compute the receptive field region for each feature, which can be used to determine exactly which image pixels are used for each output feature. )

![Receptive field illustration 5](media/f5171f8c5c7d8e62b6962c16.png)

So, we obtain the general recurrence equation (which is [first-order, non-homogeneous, with variable coefficients](https://en.wikipedia.org/wiki/Recurrence_relation#Solving_first-order_non-homogeneous_recurrence_relations_with_variable_coefficients) ):

```math
r_{l-1} = s_l \cdot r_{l} + (k_l - s_l) \quad (1)
```

This equation can be used in a recursive algorithm to compute the receptive field size of the network, $`r_0`$. However, we can do even better: we can [solve the recurrence equation](https://distill.pub/2019/computing-receptive-fields/#solving-receptive-field-size) and obtain a solution in terms of the $`k_l`$’s and $`s_l`$’s:

```math
r_0 = \sum_{l=1}^{L} \left((k_l-1)\prod_{i=1}^{l-1} s_i\right) + 1 \quad (2)
```

This expression makes intuitive sense, which can be seen by considering some special cases. For example, if all kernels are of size 1, naturally the receptive field is also of size 1. If all strides are 1, then the receptive field will simply be the sum of $`(k_l-1)`$ over all layers, plus 1, which is simple to see. If the stride is greater than 1 for a particular layer, the region increases proportionally for all layers below that one. Finally, note that padding does not need to be taken into account for this derivation.

### Computing receptive field region in input image

While it is important to know the size of the region which generates one feature in the output feature map, in many cases it is also critical to precisely localize the region which generated a feature. For example, given feature $`f_{L}(i, j)`$, what is the region in the input image which generated it? This is addressed in this section.

Let’s denote $`u_l`$ and $`v_l`$ the left-most and right-most coordinates (in $`f_l`$) of the region which is used to compute the desired feature in $`f_{L}`$. In these derivations, the coordinates are zero-indexed (i.e., the first feature in each map is at coordinate $`0`$). Note that $`u_{L} = v_{L}`$ corresponds to the location of the desired feature in $`f_{L}`$. The figure below illustrates a simple 2-layer network, where we highlight the region in $`f_0`$ which is used to compute the first feature from $`f_2`$. Note that in this case the region includes some padding. In this example, $`u_2=v_2=0`$, $`u_1=0,v_1=1`$, and $`u_0=-1, v_0=4`$.

![Receptive field illustration 6](media/cbebbe6ec9042eeb7706fcea.png)

We’ll start by asking the following question: given $`u_{l}, v_{l}`$, can we compute $`u_{l-1},v_{l-1}`$?

Start with a simple case: let’s say $`u_{l}=0`$ (this corresponds to the first position in $`f_{l}`$). In this case, the left-most feature $`u_{l-1}`$ will clearly be located at $`-p_l`$, since the first feature will be generated by placing the left end of the kernel over that position. If $`u_{l}=1`$, we’re interested in the second feature, whose left-most position $`u_{l-1}`$ is $`-p_l + s_l`$; for $`u_{l}=2`$, $`u_{l-1}=-p_l + 2\cdot s_l`$; and so on. In general:

```math
\begin{aligned} u_{l-1}&= -p_l + u_{l}\cdot s_l \quad (3) \\ v_{l-1}&= -p_l + v_{l}\cdot s_l + k_l -1 \quad (4) \end{aligned}
```

where the computation of $`v_l`$ differs only by adding $`k_l-1`$, which is needed since in this case we want to find the right-most position.

Note that these expressions are very similar to the recursion derived for the receptive field size (1). Again, we could implement a recursion over the network to obtain $`u_l,v_l`$ for each layer; but we can also [solve for $`u_0,v_0`$](https://distill.pub/2019/computing-receptive-fields/#solving-receptive-field-region) and obtain closed-form expressions in terms of the network parameters:

```math
\begin{aligned} u_0&= u_{L}\prod_{i=1}^{L}s_i - \sum_{l=1}^{L} p_l\prod_{i=1}^{l-1} s_i \quad (5) \end{aligned}
```

This gives us the left-most feature position in the input image as a function of the padding ($`p_l`$) and stride ($`s_l`$) applied in each layer of the network, and of the feature location in the output feature map ($`u_{L}`$).

And for the right-most feature location $`v_0`$:

```math
\begin{aligned} v_0&= v_{L}\prod_{i=1}^{L}s_i -\sum_{l=1}^{L}(1 + p_l - k_l)\prod_{i=1}^{l-1} s_i \quad (6) \end{aligned}
```

Note that, different from (5), this expression also depends on the kernel sizes ($`k_l`$) of each layer.

**Relation between receptive field size and region.** You may be wondering that the receptive field size $`r_0`$ must be directly related to $`u_0`$ and $`v_0`$. Indeed, this is the case; it is easy to show that $`r_0 = v_0 - u_0 + 1`$, which we leave as a follow-up exercise for the curious reader. To emphasize, this means that we can rewrite (6) as:

```math
\begin{aligned} v_0&= u_0 + r_0 - 1 \quad (7) \end{aligned}
```

**Effective stride and effective padding.** To compute $`u_0`$ and $`v_0`$ in practice, it is convenient to define two other variables, which depend only on the paddings and strides of the different layers:

- *effective stride* $`S_l = \prod_{i=l+1}^{L}s_i`$: the stride between a given feature map $`f_l`$ and the output feature map $`f_{L}`$
- *effective padding* $`P_l = \sum_{m=l+1}^{L}p_m\prod_{i=l+1}^{m-1} s_i`$: the padding between a given feature map $`f_l`$ and the output feature map $`f_{L}`$

With these definitions, we can rewrite (5) as:

```math
\begin{aligned} u_0&= -P_0 + u_{L}\cdot S_0 \quad (8) \end{aligned}
```

Note the resemblance between (8) and (3). By using $`S_l`$ and $`P_l`$, one can compute the locations $`u_l,v_l`$ for feature map $`f_l`$ given the location at the output feature map $`u_{L}`$. When one is interested in computing feature locations for a given network, it is handy to pre-compute three variables: $`P_0,S_0,r_0`$. Using these three, one can obtain $`u_0`$ using (8) and $`v_0`$ using (7). This allows us to obtain the mapping from any output feature location to the input region which influences it.

It is also possible to derive recurrence equations for the effective stride and effective padding. It is straightforward to show that:

```math
\begin{aligned} S_{l-1}&= s_l \cdot S_l \quad (9) \\ P_{l-1}&= s_l \cdot P_l + p_l \quad (10) \end{aligned}
```

These expressions will be handy when deriving an algorithm to solve the case for arbitrary computation graphs, presented in the next section.

**Center of receptive field region.** It is also interesting to derive an expression for the center of the receptive field region which influences a particular output feature. This can be used as the location of the feature in the input image (as done for recent deep learning-based local features [\[noh2017large\]](https://distill.pub/2019/computing-receptive-fields/#references), for example).

We define the center of the receptive field region for each layer $`l`$ as $`c_l = \frac{u_l + v_l}{2}`$. Given the above expressions for $`u_0,v_0,r_0`$, it is straightforward to derive $`c_0`$ (remember that $`u_{L}=v_{L}`$):

```math
\begin{aligned} c_0&= u_{L}\prod_{i=1}^{L}s_i - \sum_{l=1}^{L} \left(p_l - \frac{k_l - 1}{2}\right)\prod_{i=1}^{l-1} s_i \nonumber \\&= u_{L}\cdot S_0 - \sum_{l=1}^{L} \left(p_l - \frac{k_l - 1}{2}\right)\prod_{i=1}^{l-1} s_i \nonumber \\&= -P_0 + u_{L}\cdot S_0 + \left(\frac{r_0 - 1}{2}\right) \quad (11) \end{aligned}
```

This expression can be compared to (8) to observe that the center is shifted from the left-most pixel by $`\frac{r_0 - 1}{2}`$, which makes sense. Note that the receptive field centers for the different output features are spaced by the effective stride $`S_0`$, as expected. Also, it is interesting to note that if $`p_l = \frac{k_l - 1}{2}`$ for all $`l`$, the centers of the receptive field regions for the output features will be aligned to the first image pixel and located at $`{0, S_0, 2S_0, 3S_0, \ldots}`$ (note that in this case all $`k_l`$’s must be odd).

**Other network operations.** The derivations provided in this section cover most basic operations at the core of convolutional neural networks. A curious reader may be wondering about other commonly-used operations, such as dilation, upsampling, etc. You can find a discussion on these [in the appendix](https://distill.pub/2019/computing-receptive-fields/#other-network-operations).

## Arbitrary computation graphs

Most state-of-the-art convolutional neural networks today (e.g., ResNet [\[he2016deep\]](https://distill.pub/2019/computing-receptive-fields/#references) or Inception [\[szegedy2016inception\]](https://distill.pub/2019/computing-receptive-fields/#references)) rely on models where each layer may have more than one input, which means that there might be several different paths from the input image to the final output feature map. These architectures are usually represented using directed acyclic computation graphs, where the set of nodes $`\mathcal{L}`$ represents the layers and the set of edges $`\mathcal{E}`$ encodes the connections between them (the feature maps flow through the edges).

The computation presented in the previous section can be used for each of the possible paths from input to output independently. The situation becomes trickier when one wants to take into account all different paths to find the receptive field size of the network and the receptive field regions which correspond to each of the output features.

**Alignment issues.** The first potential issue is that one output feature may be computed using misaligned regions of the input image, depending on the path from input to output. Also, the relative position between the image regions used for the computation of each output feature may vary. As a consequence, **the receptive field size may not be shift-invariant**  . This is illustrated in the figure below with a toy example, in which case the centers of the regions used in the input image are different for the two paths from input to output.

![Receptive field illustration 7](media/de3e86920aa3ca981e8d6899.png)

In this example, padding is used only for the left branch. The first three layers are convolutional, while the last layer performs a simple addition. The relative position between the receptive field regions of the left and right paths is inconsistent for different output features, which leads to a lack of alignment (this can be seen by hovering over the different output features). Also, note that the receptive field size for each output feature may be different. For the second feature from the left, $`6`$ input samples are used, while only $`5`$ are used for the third feature. This means that the receptive field size may not be shift-invariant when the network is not aligned.

For many computer vision tasks, it is highly desirable that output features be aligned: “image-to-image translation” tasks (e.g., semantic segmentation, edge detection, surface normal estimation, colorization, etc), local feature matching and retrieval, among others.

When the network is aligned, all different paths lead to output features being centered consistently in the same locations. All different paths must have the same effective stride. It is easy to see that the receptive field size will be the largest receptive field among all possible paths. Also, the effective padding of the network corresponds to the effective padding for the path with largest receptive field size, such that one can apply (8), (11) to localize the region which generated an output feature.

The figure below gives one simple example of an aligned network. In this case, the two different paths lead to the features being centered at the same locations. The receptive field size is $`3`$, the effective stride is $`4`$ and the effective padding is $`1`$.

![Receptive field illustration 8](media/9268b5ac7a17777e11b1f5c9.png)

**Alignment criteria**  . More precisely, for a network to be aligned at every layer, we need every possible pair of paths $`i`$ and $`j`$ to have $`c_l^{(i)} = c_l^{(j)}`$ for any layer $`l`$ and output feature $`u_{L}`$. For this to happen, we can see from (11) that two conditions must be satisfied:

```math
\begin{aligned} S_l^{(i)}&= S_l^{(j)} \quad (12) \\ -P_l^{(i)} + \left(\frac{r_l^{(i)} - 1}{2}\right)&= -P_l^{(j)} + \left(\frac{r_l^{(j)} - 1}{2}\right) \quad (13) \end{aligned}
```

for all $`i,j,l`$.

**Algorithm for computing receptive field parameters: sketch.** It is straightforward to develop an efficient algorithm that computes the receptive field size and associated parameters for such computation graphs. Naturally, a brute-force approach is to use the expressions presented above to compute the receptive field parameters for each route from the input to output independently, coupled with some bookkeeping in order to compute the parameters for the entire network. This method has a worst-case complexity of $`\mathcal{O}\left(\left|\mathcal{E}\right| \times \left|\mathcal{L}\right|\right)`$.

But we can do better. Start by topologically sorting the computation graph. The sorted representation arranges the layers in order of dependence: each layer’s output only depends on layers that appear before it. By visiting layers in reverse topological order, we ensure that all paths from a given layer $`l`$ to the output layer $`L`$ have been taken into account when $`l`$ is visited. Once the input layer $`l=0`$ is reached, all paths have been considered and the receptive field parameters of the entire model are obtained. The complexity of this algorithm is $`\mathcal{O}\left(\left|\mathcal{E}\right| + \left|\mathcal{L}\right|\right)`$, which is much better than the brute-force alternative.

As each layer is visited, some bookkeeping must be done in order to keep track of the network’s receptive field parameters. In particular, note that there might be several different paths from layer $`l`$ to the output layer $`L`$. In order to handle this situation, we keep track of the parameters for $`l`$ and update them if a new path with larger receptive field is found, using expressions (1), (9) and (10). Similarly, as the graph is traversed, it is important to check that the network is aligned. This can be done by making sure that the receptive field parameters of different paths satisfy (12) and (13).

## Discussion: receptive fields of modern networks

In this section, we present the receptive field parameters of modern convolutional networks ( The models used for receptive field computations, as well as the accuracy reported on ImageNet experiments, are drawn from the [TF-Slim image classification model library](https://github.com/tensorflow/models/tree/master/research/slim). )  , which were computed using the new open-source library (script [here](https://github.com/google-research/receptive_field/blob/master/receptive_field/python/util/examples/rf_benchmark.py)). The pre-computed parameters for AlexNet [\[krizhevsky2012imagenet\]](https://distill.pub/2019/computing-receptive-fields/#references), VGG [\[simonyan2015very\]](https://distill.pub/2019/computing-receptive-fields/#references), ResNet [\[he2016deep\]](https://distill.pub/2019/computing-receptive-fields/#references), Inception [\[szegedy2016inception\]](https://distill.pub/2019/computing-receptive-fields/#references) and MobileNet [\[howard2017mobilenets\]](https://distill.pub/2019/computing-receptive-fields/#references) are presented in the table below. For a more comprehensive list, including intermediate network end-points, see [this table](https://github.com/google-research/receptive_field/blob/master/receptive_field/RECEPTIVE_FIELD_TABLE.md).

|    ConvNet Model    | Receptive Field (r) | Effective Stride (S) | Effective Padding (P) |                Model Year                 |
|:-------------------:|:-------------------:|:--------------------:|:---------------------:|:-----------------------------------------:|
|     alexnet_v2      |         195         |          32          |          64           | [2014](https://arxiv.org/abs/1404.5997v2) |
|       vgg_16        |         212         |          32          |          90           |  [2014](https://arxiv.org/abs/1409.1556)  |
|    mobilenet_v1     |         315         |          32          |          126          | [2017](https://arxiv.org/abs/1704.04861)  |
|  mobilenet_v1_075   |         315         |          32          |          126          | [2017](https://arxiv.org/abs/1704.04861)  |
|    resnet_v1_50     |         483         |          32          |          239          | [2015](https://arxiv.org/abs/1512.03385)  |
|    inception_v2     |         699         |          32          |          318          | [2015](https://arxiv.org/abs/1502.03167)  |
|    resnet_v1_101    |        1027         |          32          |          511          | [2015](https://arxiv.org/abs/1512.03385)  |
|    inception_v3     |        1311         |          32          |          618          | [2015](https://arxiv.org/abs/1512.00567)  |
|    resnet_v1_152    |        1507         |          32          |          751          | [2015](https://arxiv.org/abs/1512.03385)  |
|    resnet_v1_200    |        1763         |          32          |          879          | [2015](https://arxiv.org/abs/1512.03385)  |
|    inception_v4     |        2071         |          32          |          998          | [2016](https://arxiv.org/abs/1602.07261)  |
| inception_resnet_v2 |        3039         |          32          |         1482          | [2016](https://arxiv.org/abs/1602.07261)  |

As models evolved, from AlexNet, to VGG, to ResNet and Inception, the receptive fields increased (which is a natural consequence of the increased number of layers). In the most recent networks, the receptive field usually covers the entire input image: this means that the context used by each feature in the final output feature map includes all of the input pixels.

We can also relate the growth in receptive fields to increased classification accuracy. The figure below plots ImageNet top-1 accuracy as a function of the network’s receptive field size, for the same networks listed above. The circle size for each data point is proportional to the number of floating-point operations (FLOPs) for each architecture.

![Receptive field illustration 9](media/59b6fb032833cfb9cb5349f3.png)

We observe a logarithmic relationship between classification accuracy and receptive field size, which suggests that large receptive fields are necessary for high-level recognition tasks, but with diminishing rewards. For example, note how MobileNets achieve high recognition performance even if using a very compact architecture: with depth-wise convolutions, the receptive field is increased with a small compute footprint. In comparison, VGG-16 requires 27X more FLOPs than MobileNets, but produces a smaller receptive field size; even if much more complex, VGG’s accuracy is only slightly better than MobileNet’s. This suggests that networks which can efficiently generate large receptive fields may enjoy enhanced recognition performance.

Let us emphasize, though, that the receptive field size is not the only factor contributing to the improved performance mentioned above. Other factors play a very important role: network depth (i.e., number of layers) and width (i.e., number of filters per layer), residual connections, batch normalization, to name only a few. In other words, while we conjecture that a large receptive field is necessary, by no means it is sufficient. ( Additional experimentation is needed to confirm this hypothesis: for example, researchers may experimentally investigate how classification accuracy changes as kernel sizes and strides vary for different architectures. This may indicate if, at least for those architectures, a large receptive field is necessary. )

Finally, note that a given feature is not equally impacted by all input pixels within its receptive field region: the input pixels near the center of the receptive field have more “paths” to influence the feature, and consequently carry more weight. The relative importance of each input pixel defines the *effective receptive field* of the feature. Recent work [\[luo2016understanding\]](https://distill.pub/2019/computing-receptive-fields/#references) provides a mathematical formulation and a procedure to measure effective receptive fields, experimentally observing a Gaussian shape, with the peak at the receptive field center. Better understanding the relative importance of input pixels in convolutional neural networks is an active research topic.

<!-- reading-navigation -->
[Open full HTML edition](receptive-fields.html) · [← Previous · Pooling](pooling.html) · [Contents](README.md) · [Next · Masked convolutions and receptive fields →](visual-receptive-field.html)
<!-- /reading-navigation -->
