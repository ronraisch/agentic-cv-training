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

- [Why retain this route](#why-retain-this-route)

- [Compilation and memory](#compilation-and-memory)

- [Ownership in C++](#ownership-in-c)

- [Modern language features](#modern-language-features)

- [Make, CMake and linker maps](#make-cmake-and-linker-maps)

- [Binary neural networks](#binary-neural-networks)

- [Following a small C++ build](#following-a-small-c-build)

</details>

## Why retain this route

A camera hands you a buffer. You save a pointer to the first pixel. One frame later the pointer still has the same value, but the pixel has changed. To explain that, separate an address from the lifetime of what lives there.

You’ll meet C++ when a Python array crosses into a native library. The most useful first question is who may reuse the memory while your code is reading it.

The Vortex material asks a practical question about edge devices. Can a program process frames at the camera’s rate within a fixed memory budget? At 30 frames per second a serial pipeline gets roughly 33 ms per frame. Counting allocations, copies and stalls can explain more than timing the arithmetic alone.

## Compilation and memory

The compiler turns each source file into an object file. The linker joins those files and resolves references to definitions. A missing declaration can stop compilation. A declared function with no linked definition can survive until linking.

Suppose main.cpp includes a declaration for area but its definition lives in geometry.cpp. Preprocessing expands the include. Compilation checks the call against the declaration and produces object code. Linking must find a definition with exactly the expected signature. Forget the header and compilation may fail. Forget geometry.o and the linker reports an unresolved symbol.

A local array usually lives for the enclosing block. A dynamically allocated buffer can outlive that block, provided someone retains ownership. For a contiguous row of floats the address of element i advances by i times sizeof(float) bytes. An image can include padding between rows, so use its actual row stride when computing the next row.

## Ownership in C++

An object can own a resource and release it in its destructor. This pattern, called RAII, lets a vector clean up its storage even when an exception leaves the function early.

Imagine a decoder that returns a buffer and expects you to call its release function. Wrap the pointer in a resource-owning object whose destructor calls that function. If an exception interrupts processing, leaving scope destroys the owner and releases the buffer. This is resource acquisition is initialization, or RAII.

A unique_ptr with a suitable deleter can transfer the buffer to a worker. A shared_ptr can extend its lifetime across several consumers. Sharing the owner leaves a separate question about simultaneous writes. Use immutable access or coordinate the writers.

<a name="start-with-a-case"></a>

## Copying an address does not copy ownership

A pointer into a vector borrows storage. Growing the vector may force it to move. Even if the vector itself survives, earlier pointers into its old allocation can become invalid.

Draw two boxes for two objects and arrows from both to one allocation. A default memberwise copy duplicates the address. If both destructors free it, the second release is invalid. If neither does, it leaks. A vector member gives ordinary value copies their own storage. A unique owner makes accidental copying a compile-time error.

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

## Modern language features

Use a unique_ptr for a single owner and move it when responsibility changes hands. A span describes a range without extending its lifetime. A lambda that captures a local by reference has the same lifetime problem if queued for later.

C++11 introduced move operations that let a destination take over resources. After moving a standard vector, you can destroy or reassign the source, but you should avoid relying on its old contents. A range loop with auto copies each element. With const auto& it reads the existing element. That single character can matter for large image objects.

## Make, CMake and linker maps

CMake describes targets and their dependencies. A build tool such as Make executes the resulting rules. When the wrong implementation appears in a binary, inspect the link command and linker map to see which object supplied the symbol.

Make decides which recipes to run by following prerequisites and comparing modification times. A missing header dependency can leave an old object in an apparently successful build. CMake describes targets, include paths and libraries, then generates rules for a chosen backend.

On a small device inspect the linker map. Read-only constants, initialized data and zero-initialized storage consume different resources. A large zero-initialized array can occupy substantial RAM while adding very little to the executable file.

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

## Binary neural networks

Storage choices even change the arithmetic you can afford. Encode +1 and −1 as bits. Equal signs contribute +1 to a dot product and unequal signs contribute −1. For n pairs with m matches, the sum is 2m − n. XNOR and a bit count give m.

Pack 64 binary signs into a word. XNOR sets one bit for each matching sign. Population count tells you how many products equal +1. Subtract the remaining products to recover the signed sum. Mask unused bits in the last word. A 65-element vector has 63 padding bits that would otherwise distort the result.

For a GPU path, include the cost of copying the packed buffer to the device and synchronizing the result. A host pointer can remain valid in C++ while the device still needs its contents. Keep the backing allocation alive until the asynchronous operation finishes.

A binary layer may still use real-valued scaling factors and accumulators. Measure conversion overhead and accuracy alongside the faster inner loop.

## Following a small C++ build

Build a tiny example with a vector and a borrowed view. Draw the owner’s lifetime before adding a background worker. If the worker can outlive the owner, copy the needed data or transfer ownership before scheduling it.

Compile two translation units separately, then link them. Leave one object out and identify the missing symbol. Restore it and inspect the map. Finally time one frame with a copied buffer and one with a borrowed view whose owner remains alive. Compare pixels before drawing conclusions about speed.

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
