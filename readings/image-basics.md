<!-- reading-navigation -->
[← Previous · Matt Pocock’s skills for coding agents](matt-pocock-skills.md) · [Contents](README.md) · [Next · Vision tasks · what goes in and what comes out →](vision-tasks.html)
> Recommended first · [Read the illustrated walkthrough](image-basics.html)
<!-- /reading-navigation -->

> [Original](https://web.stanford.edu/class/cs101/image-1-introduction.html) · Nick Parlante, Stanford CS101 · [CC BY-SA 3.0 US](licenses/image-basics.txt)<br>
> Offline edition with local images and RGB sliders. We corrected two number typos in the RGB examples. Here “any color” means a color within the display’s RGB range.

---

# Image-1 Introduction to Digital Images

In this section we'll look at how digital images work. (Hat tip to Mark Guzdial and Barbara Ericson for promoting the [media computation](http://coweb.cc.gatech.edu/mediaComp-teach) idea of using images, sounds etc. to introduce computing.)

## Digital Images

- Digital images are everywhere
- Look natural, smooth
- Behind the scenes: lots of little numbers
- Aside: more compelling internet use: text or images?

You see images on computers all the time. Here we will look behind the curtain, seeing how images are put together. What looks like a whole image to us, in the computer is a structure made of many little numbers.

Here is a digital image of some yellow flowers:<br>
![yellow flowers](media/cs101/flowers.jpg)

## Zoom In - Pixels

- Zoom in 10x on upper left flower
- The image is made of "pixels"
- Each pixel: small, square, one color
- Perceive the whole scene, not tiny pixels
- "megapixel" is 1 million pixels
- How many pixels in an image 800 pixel wide, 600 pixels high?<br>
  - just multiply<br>
  - 800 x 600 = 480,000 pixels = 0.48 megapixels
- Typical digital image = 5-20 megapixels

![zoom in to see pixels](media/cs101/flowers-pixels.png)

Zooming in on the upper left flower, we can see that it is actually made of many square "pixels", each showing one color.

## X/Y Grid of Pixels

We will not work with individual x/y coordinates too much. You just need to appreciate that there is this x/y coordinate system, so that every pixel in an image has some x/y coordinate that identifies its location within the image grid.

- Pixels are organized as a x/y grid
- x=0, y=0 "origin" **upper left corner** - aka (0, 0)
- X grows going to the right
- Y grows going down
- Just like typesetting a page of text
- x=0, y=0 "origin" at upper left - (0, 0)
- x=1, y=0 neighbor to the right of origin - (1, 0)
- x=0, y=1 neighbor below the origin - (0, 1)

![grid of pixels with x,y coordinates](media/cs101/image-diagram1.png)

Now let's talk about colors.

## History Aside - Newton's Color Prism

- One of Newton's famous experiments
- White light - broken up into pure colors, continuous
- Red, orange, yellow, green, blue, indigo, violet (ROY G BIV)
- Mix select colors to make other colors
- Like running the experiment backwards to make white

![newton prism experiment](media/cs101/newton-prism.jpg)

Sir Isaac Newton did the famous prism experiment in 1665, showing that white light is made up of a spectrum pure colored light. Here is a picture of the experiment on my floor. White sunlight is coming in from the left into the glass triangular prism which splits up the light. Coming out of the prism we have a continuous range of pure colors, and a few are picked out by name: red, orange, yellow, green, blue, indigo, violet (ROY G BIV).

## RGB Color Scheme - Red Green Blue

- How to represent the color of a pixel?
- RGB - red/green/blue scheme
- Make any color by combining red/green/blue lights
- There are other schemes, but RGB is very common
- Note: mixing lights works differently from mixing paints
- Aside: technically color is a 3-dimensional space, not getting into details<br>
  - The Newton prism shows the "hue" dimension<br>
  - Other dimensions are brightness and saturation (pastel)

How to represent the color of a pixel? The red/green/blue (RGB) scheme is one popular way of representing a color in the computer. In RGB, every color is defined as a particular combination of pure red, green, and blue light.

## RGB Explorer

The best way to see how RGB works is to just play with. This [RGB Explorer](media/cs101/image-rgb-explorer.html) page which shows how any color can be made by combining red, green, and blue light. Each light is encoded as a number from 0 (off) to 255 (brightest).

## RGB - Three Numbers

- Make any color by combining red/green/blue light
- Each red/green/blue light is represented by a number 0..255<br>
  255 = maximum brightness<br>
  0 = turned off
- Therefore any color can represented by three numbers 0..255
- Not just 0 and 255, intermediate values 12, 238, 39
- e.g. r:250 g:10 b:240 - purple, or just say "250 10 240"
- e.g. r:100 g:100 b:0 - dark yellow, or just say "100 100 0"

So essentially, any color can be encoded as three numbers .. one each for red, green, and blue.

| Color       | Red number | Green number | Blue number |
|-------------|------------|--------------|-------------|
| red         | 255        | 0            | 0           |
| purple      | 255        | 0            | 255         |
| yellow      | 255        | 255          | 0           |
| dark yellow | 100        | 100          | 0           |
| white       | 255        | 255          | 255         |
| black       | 0          | 0            | 0           |

In RGB, a color is defined as a mixture of pure red, green, and blue lights of various strengths. Each of the red, green and blue light levels is encoded as a number in the range 0..255, with 0 meaning zero light and 255 meaning maximum light.

So for example (red=255, green=100, blue=0) is a color where red is maximum, green is medium, and blue is not present at all, resulting in a shade of orange. In this way, specifying the brightness 0..255 for the red, blue, and green color components of the pixel, any color can be formed.

**Pigment Note** -- you may have mixed color paints, such as adding red and green paint together. That sort of "pigment" color mixing works totally differently from the "light" mixing we have here. Light mixing is, I think, easier to follow, and in any case, is the most common way that computers store and manipulate images.

It's not required that you memorize, say, what blue=137 looks like. You just need to know the most common RGB patterns we use.

## You Try It Challenge

1\. In the [RGB Explorer](media/cs101/image-rgb-explorer.html), play with the sliders to make the light tan color of a cafe latte.

2\. Figure out how to make orange

3\. Figure out how to make brown. Brown is basically dark orange.

## In Class Demo - Super Bright LEDs

Demo! [MaxM RGB Module](http://thingm.com/products/blinkm-maxm/)

Incandescent lights can pass through a filter to give colored light. In contrast, LEDs intrinsically emit light of a specific color.

- Show pure red green blue - LED light
- Show 2-color combinations
- Show white

## Image Diagram with RGB

- Now have the complete diagram of an image
- Pixels in a grid, each identified by an x,y coordinate
- Each pixel has 3 numbers to define its color
- Written as "red:6 green:250 blue:7"
- Or just "6 250 7"

![grid of pixels with x,y coordinates and RGB numbers](media/cs101/image-diagram2.png)

## 2 CS Themes: Lots of Little Numbers + Editing

- Start with whole image
- Theme 1: image is "atomized" into lots of little numbers in the computer
- Theme 2: How do you change an image on the computer?
- Change some of the numbers → changes the image
- e.g. go through and halve all the red values
- That's where we're going

We started with a whole image, and reduced it to a big collection of small elements. This a common theme in computer science -- what looks like a complicated whole is "atomized" in the computer (made up of a very large collection of very simple elements).

So we can start with a whole, textured digital image of something. Then break it down into small square pixels. Then each pixel breaks down to 3 numbers in the range 0-255. This is a typical computer pattern -- something large and complicated is broken down and represented as a lot of little numbers if you look behind the scenes.

How to change the image? Changes to the image are done by looking at and changing the numbers that make up the image.

<!-- reading-navigation -->
[← Previous · Matt Pocock’s skills for coding agents](matt-pocock-skills.md) · [Contents](README.md) · [Next · Vision tasks · what goes in and what comes out →](vision-tasks.html)
<!-- /reading-navigation -->
