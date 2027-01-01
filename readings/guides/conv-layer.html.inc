<!-- after-title -->
<aside class="first-pass"><strong>How can a network detect the same edge at different locations?</strong>
<p>Slide the filter [−1, 1] over [1, 1, 8, 8]. The three differences are 0, 7, 0. Move the bright region one step right and predict which output changes. The same weights respond wherever the edge occurs. During training the network learns the weights from prediction errors.</p>
<p>Trace the <a href="#the-cross-correlation-operation">two-dimensional example</a>, then check the <a href="#object-edge-detection-in-images">edge map</a>. A second filter can learn the opposite edge. A later layer can combine edge maps into corners. The earlier Waldo example and the implementation are optional.</p></aside>
