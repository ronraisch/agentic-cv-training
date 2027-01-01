# Archived edge route: C/C++, ownership, builds and binary networks

[Chapter index](chapter-index.md) · [Source coverage](sources.md)

Can a worker read the first pixel after the image decoder returns? A synchronous preview works. A queued preview sometimes fails. Both received the same address. The deciding detail is which object still owns the image when the worker finally runs.

<details>
<summary>Jump to a concept</summary>

- [When an edge deployment calls for C++](#why-retain-this-route)

- [A declaration lets a call compile. The linker needs the definition](#compilation-and-memory)

- [Borrow through the call or move ownership into the queue](#ownership-in-c)

- [Use the language standard that supports your ownership design](#modern-language-features)

- [A header change must rebuild every dependent object](#make-cmake-and-linker-maps)

- [For ±1 entries the dot product is twice the matching signs minus the length](#binary-neural-networks)

- [Verify the header change with a clean rebuild](#following-a-small-c-build)

</details>

<a name="why-retain-this-route"></a>

## When an edge deployment calls for C++

The archived Vortex route covered C/C++, compilation, Make/CMake and edge models. It is a role-specific reference, not a new requirement for the Python researcher track. It remains visible so old reading subjects are not silently deleted. Internal exercise repositories and organization-specific tool walkthroughs still require their owners' access and exact materials.

<a name="compilation-and-memory"></a>

## A declaration lets a call compile. The linker needs the definition

### Read an error by asking who produced it

Suppose main.cpp calls area(width, height), a function declared in geometry.hpp and implemented in geometry.cpp. The declaration lets the compiler check the call while translating main.cpp. It tells the compiler which argument types the function expects and what it returns.

Each source file can be compiled into an object file. The object for main can still contain an unresolved reference to area. The linker joins the compiled pieces and resolves that reference. If the build omits geometry.cpp, main.cpp may compile successfully and the linker can still report an undefined reference.

A missing declaration usually means checking the header, include path or spelling. A missing definition at link time means checking whether the implementation was built, linked and compiled with the same signature. Rebuilding everything may hide an incremental-build issue, but reading the first failing stage tells you where to look.

Try this on a development machine with a C++17 compiler, in a fresh scratch directory. The shell commands create three files. The first line declares the interface. Preprocessing substitutes the header into each source, and compilation and assembly turn each resulting translation unit into an object.

```text
echo 'int area(int, int);' > geometry.hpp
printf '%s\n' '#include "geometry.hpp"' 'int main(){return area(3,2)!=6;}' > main.cpp
printf '%s\n' '#include "geometry.hpp"' 'int area(int w,int h){return w*h;}' > geometry.cpp
g++ -std=c++17 -MMD -c main.cpp geometry.cpp
g++ main.o geometry.o -o check
./check
echo $?
```

```text
0
```

The comparison in `main` returns false, which converts to exit code zero. Now omit `geometry.o` from the link command. The compiler accepted the call and the link fails because no object supplies `area`. The `-MMD` option also wrote dependency files. Inspect them before the next rebuild.

An array is a contiguous sequence; a pointer stores an address. An array can decay to a pointer in many expression contexts, but the array object and a pointer object are not interchangeable. A pointer alone does not carry the allocation length or ownership. Stack lifetime, heap allocation and object lifetime differ. A dangling pointer can appear to work before later memory reuse reveals the bug. Buffer bounds and correct allocation/deallocation pairs are essential.

<a name="ownership-in-c"></a>

## Borrow through the call or move ownership into the queue

Resource acquisition is initialization (RAII) binds resource lifetime to object lifetime, so destruction releases the resource even during exceptions. A unique pointer represents exclusive ownership; a shared pointer uses shared ownership and reference counting; a weak pointer observes shared ownership without extending it. Cycles of strong shared pointers can retain objects indefinitely. Raw pointers and references can be useful nonowning views when lifetime is clear.

Copying an owning raw pointer without a policy can lead to double deletion. The historical “Big Two” rule discussed designing copying and destruction together; modern code also considers move operations and usually favors the rule of zero by delegating resources to standard types. Move transfers or reuses resources under a type's defined semantics; it is not a promise that every moved-from object is empty. Standard containers and smart pointers reduce bespoke ownership code.

### Decide who keeps an image buffer alive

A decoder allocates a buffer and returns it to a caller. The caller hands a read-only view to a feature extractor. If the extractor uses the view only during that call, the caller can retain ownership. If the extractor queues asynchronous work and keeps the view, the buffer must stay alive until that work finishes. A view that still contains an address does not prove that the underlying object is available.

![The borrower reads after storage release. Transferring ownership keeps the storage alive for the late read.](assets/program-lifetime.svg)

Read from left to right. A late read in the upper trace would have undefined behavior. The program might even appear to work. The lower trace keeps ownership through the read.

A vector owns a resizable array. Suppose its first pixel is 17. Read before the caller returns and either owner can keep the pixel alive. Read after return and only the queued owner in the lower trace still has live storage. Assume no resizing and exactly one owner. The caller releases any remaining local storage on return.

### Let the queued callable own the pixel vector

Save this as `worker.cpp` and run `g++ -std=c++17 worker.cpp -o worker && ./worker`. A callable returned from a function is enough to model a delayed read. There are no threads here.

```text
#include <iostream>
#include <utility>
#include <vector>

auto prepare() {
    std::vector<int> pixels{17, 42};
    return [image = std::move(pixels)] {
        return image.at(0);
    };
}

int main() {
    auto read_later = prepare();
    std::cout << read_later() << '\n';
}
```

```text
17
```

The brackets introduce a lambda, a function object with its own stored values. Its `image` member is constructed by moving the vector. The local `pixels` is destroyed when `prepare` returns, while `image` lives inside the returned object. Capturing a reference to the local vector instead would leave a dangling reference. Avoid testing that version by running it. A single plausible value cannot establish validity.

One design transfers exclusive ownership to the queued work. Another makes a copy, which can be reasonable when the data is small. Shared ownership can work if several consumers genuinely need independent lifetimes, at the cost of less obvious release timing. Pick a representation that expresses which component can keep the data and for how long. At review, identify the last possible consumer. Which object guarantees the buffer survives until that read?

<a name="start-with-a-case"></a>

## Two destructors can release one buffer twice

Two objects hold the same raw pointer to one allocation. If both believe they own it and both destructors delete it, the second deletion is invalid. Copying the address was easy; deciding what the copy means was the important design question.

C++ ownership tools make that decision more explicit. Exclusive ownership, shared ownership and a borrowed view carry different lifetime expectations. Even if an address looks unchanged, using the view requires the original object and its storage to remain valid. Growing a vector can reallocate its elements while the vector itself still lives.

This archived edge-computing route uses those ideas to connect program behaviour with resource management, builds and runtime efficiency.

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

## Use the language standard that supports your ownership design

Why build with C++17 if C++11 already has lambdas and moves? The capture `[image = std::move(pixels)]` initializes a new member, a syntax introduced in C++14. The compiler also deduces the return type of `prepare` from its body. C++11 alone cannot compile this example. Check both compiler and library support when using later features like structured bindings, optional/variant, concepts and ranges.

For a fast matrix multiply, first compare outputs against a simple implementation. Then measure whether changing the layout, processing small blocks that fit in cache or operating on several values per instruction helps on your target machine.

<a name="make-cmake-and-linker-maps"></a>

## A header change must rebuild every dependent object

Read `main.d` and `geometry.d` from the first example. Both should name `geometry.hpp`. Now imagine changing only that header. If Make tracks just the two source files, neither object looks stale. Have Make read those dependency files so it knows to rebuild both objects before linking. The `-MMD` flag writes the files but cannot make the build read them.

CMake generates a build system from target and dependency definitions. Keep separate build directories for different architectures. Record the toolchain, build type, flags and linked libraries.

A linker map shows placement and contributions of symbols/sections, useful for diagnosing code/data size on constrained systems. Dead-code elimination, alignment and template instantiations affect binary size. Measure both build reproducibility and execution behavior, including a clean rebuild rather than only an incremental one.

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

## For ±1 entries the dot product is twice the matching signs minus the length

Consider four pairs of signs. Each agreement contributes +1 to their dot product and each disagreement contributes −1. Packing +1 as a one bit and −1 as a zero makes agreement a bitwise equality operation called XNOR.

| Input | + | − | + | + |
| --- | --- | --- | --- | --- |
| Weight | + | + | + | − |
| XNOR | 1 | 0 | 1 | 0 |

For n positions and m matches, the sum is m − (n − m) = 2m − n. Two matches here give zero. Flip the final weight to positive and the sum becomes two. Pack the original four signs into eight bits and fill both unused halves with zeros. XNOR counts four extra agreements. Using six matches with the true length four would give 8, impossible for four products of ±1. Mask off the padding before counting.

Binarized-network methods constrain some weights and activations to binary values, enabling compact storage and potentially efficient bitwise operations. Training commonly keeps higher-precision latent weights and uses surrogate gradients around non-differentiable quantization. The benefit depends on supported operations, packing and hardware; a binary model is not automatically faster on every GPU. First/last layers may use different precision. Compare accuracy, memory and actual end-to-end latency under the chosen implementation.

<a name="following-a-small-c-build"></a>

## Verify the header change with a clean rebuild

For an edge-role extension, a small multi-file program is enough to expose ownership and build dependencies. Changing a header should rebuild the affected targets; a clean rebuild checks whether the incremental build was hiding stale objects. Compiler or precision changes then need output comparisons as well as timing. The historical Snake, QR-reader and GEMM exercises remain options for that route.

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
