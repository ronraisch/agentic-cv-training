# Archived edge route: C/C++, ownership, builds and binary networks

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Can one address hold two different sunsets?

![At time zero a pixel buffer contains a setting sun. One frame later the same address holds a night sky.](assets/openings/development-cpp.svg)

You saved the address of the first pixel before the next frame arrived. Which picture did you save?

<details>
<summary>Check your prediction</summary>

Both views borrow the same storage. The camera wrote a new frame into it. If you need the sunset later, keep a separate copy or arrange for the producer to wait until you release the buffer.

</details>

<details>
<summary>Jump to a concept</summary>

- [A camera can overwrite a frame while its address stays the same](#why-retain-this-route)

- [Two pointers can see the same changing bytes](#compilation-and-memory)

- [An owner controls lifetime. A view borrows access](#ownership-in-c)

- [Copying the pointer leaves both readers sharing the buffer](#start-with-a-case)

- [Moving a vector transfers ownership. A span still borrows](#modern-language-features)

- [The compiler checks each file. The linker needs every definition used](#make-cmake-and-linker-maps)

- [Matching bits turn a binary dot product into a count](#binary-neural-networks)

- [Omit an object file to reproduce a missing definition](#following-a-small-c-build)

</details>

<a name="why-retain-this-route"></a>

## A camera can overwrite a frame while its address stays the same

The sunset vanished while the address stayed put. To understand how, give the camera a deadline. At 30 frames per second, a serial pipeline gets just over 33 milliseconds before the next frame arrives. Allocating a new image every time costs money in that budget. Reusing one buffer is tempting.

![Two frames reuse the address 0x10. The first contents disappear when the second frame is written.](assets/atlas/33-0.svg)

The archived Vortex exercise makes this trade concrete. Can we promise that a reader finishes before the next write? If we can’t, what would it cost to keep the frame?

<a name="compilation-and-memory"></a>

## Two pointers can see the same changing bytes

Before chasing a memory bug, separate two kinds of build failure. Put the declaration of area in a header, its definition in geometry.cpp and a call in main.cpp. Preprocessing expands the include. Compilation can check the call and emit object code using just the declaration. Linking has to find the matching definition.

Hide the header. The compiler no longer knows which function you mean. Restore it and omit geometry.o from the link command. The compiler is quite happy. The linker is the first tool with enough information to object.

Now take a row of floats. Consecutive elements start sizeof(float) bytes apart. The next row may include padding. In the picture each cell is one byte. To move down one row, should the reader advance three bytes or four?

![The fourth byte of every row is padding. The next row starts at offset 4.](assets/worked/development-cpp-0.svg)

The fourth byte of every row is padding. The next row starts at offset 4.

Three lands on padding. This sort of bug produces a remarkably convincing diagonal smear.

<a name="ownership-in-c"></a>

## An owner controls lifetime. A view borrows access

Knowing the correct address is only half the job. A local array normally dies at the end of its block. A dynamically allocated buffer can survive the function that created it, provided something remains responsible for releasing it.

| Handle | Owns? | Can outlive data safely? |
| --- | --- | --- |
| unique_ptr | yes | keeps it alive |
| span | no | cannot read it |

Imagine that the camera library requires a special release call. Bind that call to the destructor of an owner. If processing throws an exception, leaving scope destroys the owner and releases the resource. That is the useful promise behind RAII, resource acquisition is initialization.

A unique_ptr with a suitable deleter can hand ownership to one worker. A shared_ptr can keep a frame alive for several readers. Neither prevents a producer from overwriting the contents unless the producer honours the lifetime agreement.

<a name="start-with-a-case"></a>

## Copying the pointer leaves both readers sharing the buffer

Run this little storage experiment. Python’s bytearray lets us reproduce reuse without dereferencing a dangling C++ pointer. Predict both values first.

```python
frame = bytearray([240])
view = memoryview(frame)
snapshot = bytes(frame)
frame[0] = 12
print(view[0], snapshot[0])
```

```text
12 240
```

The view reads today’s bytes. The snapshot reads yesterday’s. Now imagine copying a C++ object whose destructor frees a raw pointer. Both objects may claim the same allocation. Destroying one leaves the other pointing at released memory. A second release is invalid. A vector gives you value semantics when a private copy is what you intended.

![Two owners. One allocation. Trouble. Owner A; One allocation; Owner B](assets/development-cpp-toy.svg)

### Self-check

An asynchronous task retains a view into a caller-owned buffer. What must hold until the task finishes?

- A. The underlying buffer stays alive

- B. The compiler disables optimization

- C. The view's numeric address stays the same, regardless of lifetime

- D. The caller's function returns immediately

<details>
<summary>Show answer and explanation</summary>

**A. The underlying buffer stays alive**

A view borrows access. Its address does not extend the lifetime of the data it refers to.

</details>

<a name="modern-language-features"></a>

## Moving a vector transfers ownership. A span still borrows

C++11 made resource transfers explicit through moves. A moved-from standard vector remains valid for destruction or reassignment. Its old contents are no longer yours to rely on. A range loop using auto copies each element. Using const auto& reads the existing one.

| After move | Owner | Size |
| --- | --- | --- |
| Source | moved from | unspecified |
| Destination | new owner | 8 |

A span borrows a range without keeping it alive. Even an owner that stays alive can move its storage when a vector grows. The same reasoning applies to a lambda capturing a local variable by reference. Draw the moment the queued callback runs. If the scope has ended by then, the callback needs a different arrangement.

<a name="make-cmake-and-linker-maps"></a>

## The compiler checks each file. The linker needs every definition used

Change the release function’s signature in the header and rebuild. Make uses prerequisites and timestamps to decide which recipes to run. A missing dependency can leave one caller using yesterday’s signature. CMake describes targets, include paths and libraries and generates rules for a build backend.

| Change | Stage |
| --- | --- |
| Unknown name | compile |
| Missing definition | link |

Read the linker map to find which object supplied a symbol and where its data landed. A large zero-initialized frame buffer may barely change executable size while consuming scarce RAM at runtime. File size is a poor proxy for peak memory.

### Self-check

Changing a shared header should affect two translation units, but neither rebuilds. What should you inspect first?

- A. Whether the build graph records dependencies on the header

- B. The model's training loss

- C. The shape of the output tensor

- D. The image format

<details>
<summary>Show answer and explanation</summary>

**A. Whether the build graph records dependencies on the header**

Incremental builds rely on dependency edges. Missing header dependencies can leave stale objects in the build.

</details>

<a name="binary-neural-networks"></a>

## Matching bits turn a binary dot product into a count

What else could we pack into those bytes? Suppose a layer accepts only +1 and −1. Equal signs multiply to +1 and unequal signs to −1. Encode each sign as a bit and XNOR marks the agreements. A population count gives their number m. Across n pairs, the dot product is m − (n − m) = 2m − n.

![Six agreements add six. Two disagreements subtract two. The binary dot product is four.](assets/atlas/33-6.svg)

If n is 65, the last 64-bit word has 63 spare bits. Mask them before counting. A fast inner loop that quietly adds 63 votes has solved the wrong problem. Account for packing, scaling factors and accumulator precision in the comparison.

<a name="following-a-small-c-build"></a>

## Omit an object file to reproduce a missing definition

Build with both translation units, then deliberately omit one to identify the error stage. Once it runs, compare an owned copy with a borrowed frame. Time from camera delivery until the last consumer finishes. For a GPU include transfers and completion of asynchronous work.

| Linked files | Outcome |
| --- | --- |
| main.o | undefined symbol |
| main.o + frame.o | resolved |

The winning design must still show the sunset when a slow reader asks for frame 41 after frame 42 has arrived. That one test makes the lifetime requirement precise.

<details>
<summary>Original source references and provenance</summary>

Original teaching text covering the cited topics, not a verbatim mirror. These references are provenance; no external reading is required to use this chapter.

- [http://c-faq.com/](http://c-faq.com/)

- [http://make.mad-scientist.net/papers/advanced-auto-dependency-generation/](http://make.mad-scientist.net/papers/advanced-auto-dependency-generation/)

- [http://make.mad-scientist.net/papers/multi-architecture-builds/](http://make.mad-scientist.net/papers/multi-architecture-builds/)

- [http://www.cplusplus.com/doc/tutorial/](http://www.cplusplus.com/doc/tutorial/)

- [http://www.ericbrasseur.org/cppcen.html](http://www.ericbrasseur.org/cppcen.html)

- [https://arxiv.org/abs/1602.02830](https://arxiv.org/abs/1602.02830)

- [https://berthub.eu/articles/posts/cpp-intro/](https://berthub.eu/articles/posts/cpp-intro/)

- [https://docs.google.com/presentation/d/1XTYlX8d0c-5N5RRqymkGA0HoNu9oQmgcORKBZ5_61Uc/edit](https://docs.google.com/presentation/d/1XTYlX8d0c-5N5RRqymkGA0HoNu9oQmgcORKBZ5_61Uc/edit)

- [https://github.com/CVBranch/Fast-GEMM](https://github.com/CVBranch/Fast-GEMM)

- [https://github.com/CVBranch/QR-Reader](https://github.com/CVBranch/QR-Reader)

- [https://github.com/planetchili/snek](https://github.com/planetchili/snek)

- [https://hackaday.com/2019/07/30/c20-is-feature-complete-heres-what-changes-are-coming/](https://hackaday.com/2019/07/30/c20-is-feature-complete-heres-what-changes-are-coming/)

- [https://interrupt.memfault.com/blog/get-the-most-out-of-the-linker-map-file](https://interrupt.memfault.com/blog/get-the-most-out-of-the-linker-map-file)

- [https://medium.com/@__r/installing-clion-on-windows-for-c-c-newbies-like-me-4a346aaf9557](https://medium.com/@__r/installing-clion-on-windows-for-c-c-newbies-like-me-4a346aaf9557)

- [https://smartbear.com/blog/develop/the-biggest-changes-in-c11-and-why-you-should-care/](https://smartbear.com/blog/develop/the-biggest-changes-in-c11-and-why-you-should-care/)

- [https://www.artima.com/cppsource/bigtwo.html](https://www.artima.com/cppsource/bigtwo.html)

- [https://www.codingame.com/playgrounds/2205/7-features-of-c17-that-will-simplify-your-code/introduction](https://www.codingame.com/playgrounds/2205/7-features-of-c17-that-will-simplify-your-code/introduction)

- [https://www.cprogramming.com/challenge.html?inl=nv](https://www.cprogramming.com/challenge.html?inl=nv)

- [https://www.geeksforgeeks.org/difference-pointer-array-c/](https://www.geeksforgeeks.org/difference-pointer-array-c/)

- [https://www.gnu.org/software/make/manual/make.html](https://www.gnu.org/software/make/manual/make.html)

- [https://www.learn-c.org/](https://www.learn-c.org/)

- [https://www.tutorialspoint.com/makefile/why_makefile.htm](https://www.tutorialspoint.com/makefile/why_makefile.htm)

</details>

**Try it yourself**

Six of eight binary signs agree. What is the dot product?

<details>
<summary>Check my reasoning</summary>

Six positive products and two negative products sum to four.

</details>
