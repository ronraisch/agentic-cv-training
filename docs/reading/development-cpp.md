# Archived edge route: C/C++, ownership, builds and binary networks

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

## Why did a perfectly good pixel turn into garbage?

A camera hands you a buffer. You save a pointer to the first pixel. One frame later the pointer still has the same value, but the pixel has changed. To explain that, separate an address from the lifetime of what lives there.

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

You’ll meet C++ when a Python array crosses into a native library. The most useful first question is who may reuse the memory while your code is reading it.

<details>
<summary>Read the full explanation</summary>

The archived Vortex route covered C/C++, compilation, Make/CMake and edge models. It is a role-specific reference, not a new requirement for the Python researcher track. It remains visible so old reading subjects are not silently deleted. Internal exercise repositories and organization-specific tool walkthroughs still require their owners' access and exact materials.

</details>

## Compilation and memory

The compiler turns each source file into an object file. The linker joins those files and resolves references to definitions. A missing declaration can stop compilation. A declared function with no linked definition can survive until linking.

<details>
<summary>Read the full explanation</summary>

### Read an error by asking who produced it

Suppose main.cpp calls area(width, height), a function declared in geometry.hpp and implemented in geometry.cpp. The declaration lets the compiler check the call while translating main.cpp. It tells the compiler which argument types the function expects and what it returns.

Each source file can be compiled into an object file. The object for main can still contain an unresolved reference to area. The linker joins the compiled pieces and resolves that reference. If the build omits geometry.cpp, main.cpp may compile successfully and the linker can still report an undefined reference.

A missing declaration usually means checking the header, include path or spelling. A missing definition at link time means checking whether the implementation was built, linked and compiled with the same signature. Rebuilding everything may hide an incremental-build issue, but reading the first failing stage tells you where to look.

A C/C++ build preprocesses source, compiles translation units, assembles object code and links definitions into a program or library. A declaration tells the compiler an interface; a definition provides storage or implementation. Missing symbols are often link-time problems, while incompatible declarations can create subtler errors. Header dependencies and compiler flags form part of a reproducible build.

An array is a contiguous sequence; a pointer stores an address. An array can decay to a pointer in many expression contexts, but the array object and a pointer object are not interchangeable. A pointer alone does not carry the allocation length or ownership. Stack lifetime, heap allocation and object lifetime differ. A dangling pointer can appear to work before later memory reuse reveals the bug. Buffer bounds and correct allocation/deallocation pairs are essential.

</details>

## Ownership in C++

An object can own a resource and release it in its destructor. This pattern, called RAII, lets a vector clean up its storage even when an exception leaves the function early.

<details>
<summary>Read the full explanation</summary>

RAII binds resource lifetime to object lifetime, so destruction releases the resource even during exceptions. A unique pointer represents exclusive ownership; a shared pointer uses shared ownership and reference counting; a weak pointer observes shared ownership without extending it. Cycles of strong shared pointers can retain objects indefinitely. Raw pointers and references can be useful nonowning views when lifetime is clear.

Copying an owning raw pointer without a policy can lead to double deletion. The historical “Big Two” rule discussed designing copying and destruction together; modern code also considers move operations and usually favors the rule of zero by delegating resources to standard types. Move transfers or reuses resources under a type's defined semantics; it is not a promise that every moved-from object is empty. Standard containers and smart pointers reduce bespoke ownership code.

### Decide who keeps an image buffer alive

A decoder allocates a buffer and returns it to a caller. The caller hands a read-only view to a feature extractor. If the extractor uses the view only during that call, the caller can retain ownership. If the extractor queues asynchronous work and keeps the view, the buffer must stay alive until that work finishes. A view that still contains an address does not prove that the underlying object is available.

One design transfers exclusive ownership to the queued work. Another makes a copy, which can be reasonable when the data is small. Shared ownership can work if several consumers genuinely need independent lifetimes, at the cost of less obvious release timing. Pick a representation that expresses which component can keep the data and for how long. The right question to ask at review is when the memory can be released, and what proves every consumer is finished.

</details>

<a name="start-with-a-case"></a>

## Copying an address does not copy ownership

A pointer into a vector borrows storage. Growing the vector may force it to move. Even if the vector itself survives, earlier pointers into its old allocation can become invalid.

<details>
<summary>Read the full explanation</summary>

Two objects hold the same raw pointer to one allocation. If both believe they own it and both destructors delete it, the second deletion is invalid. Copying the address was easy; deciding what the copy means was the important design question.

![Two owners. One allocation. Trouble. Owner A; One allocation; Owner B](assets/development-cpp-toy.svg)

C++ ownership tools make that decision more explicit. Exclusive ownership, shared ownership and a borrowed view carry different lifetime expectations. A view can remain a valid address value after the object it referred to has already been destroyed.

This archived edge-computing route uses those ideas to connect program behaviour with resource management, builds and runtime efficiency.

</details>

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

<details>
<summary>Read the full explanation</summary>

C++11 introduced broad support for move semantics, lambdas, type inference and standard concurrency facilities. Later standards add tools such as structured bindings, optional/variant, concepts and ranges. Exact compiler and standard-library support must be checked for a chosen toolchain. The learning goal is to write explicit ownership and clear interfaces, not memorize a feature release list. A fast matrix-multiplication exercise illustrates cache blocking, layout, vectorization and the need to verify numerical results before claiming speed.

</details>

## Make, CMake and linker maps

CMake describes targets and their dependencies. A build tool such as Make executes the resulting rules. When the wrong implementation appears in a binary, inspect the link command and linker map to see which object supplied the symbol.

<details>
<summary>Read the full explanation</summary>

Make rebuilds targets based on dependency relationships and freshness rules. Automatic header dependency generation prevents a changed header from leaving stale object files. Separate build directories/configurations for different architectures avoid mixing incompatible objects. CMake generates a build system from higher-level target/dependency definitions; it is not the compiler. Record toolchain, build type, flags and linked libraries.

A linker map shows placement and contributions of symbols/sections, useful for diagnosing code/data size on constrained systems. Dead-code elimination, alignment and template instantiations affect binary size. Measure both build reproducibility and execution behavior, including a clean rebuild rather than only an incremental one.

</details>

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

<details>
<summary>Read the full explanation</summary>

Binarized-network methods constrain some weights and activations to binary values, enabling compact storage and potentially efficient bitwise operations. Training commonly keeps higher-precision latent weights and uses surrogate gradients around non-differentiable quantization. The benefit depends on supported operations, packing and hardware; a binary model is not automatically faster on every GPU. First/last layers may use different precision. Compare accuracy, memory and actual end-to-end latency under the chosen implementation.

</details>

## Following a small C++ build

Build a tiny example with a vector and a borrowed view. Draw the owner’s lifetime before adding a background worker. If the worker can outlive the owner, copy the needed data or transfer ownership before scheduling it.

<details>
<summary>Read the full explanation</summary>

For an edge-role extension, a small multi-file program is enough to expose ownership and build dependencies. Changing a header should rebuild the affected targets; a clean rebuild checks whether the incremental build was hiding stale objects. Compiler or precision changes then need output comparisons as well as timing. The historical Snake, QR-reader and GEMM exercises remain options for that route.

</details>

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
