# Checking equations in the readings

Run `python tools/check_reading_math.py` for markup and `python tools/check_rendered_math.py` for browser output. The second command needs Python Playwright and Chromium. CI pins the version in [course-ci](../../.github/workflows/ci.yml). Set CHROMIUM to a local executable to reuse it.

For a published public commit, run

```bash
python tools/check_rendered_math.py --github "ronraisch/agentic-cv-training/$(git rev-parse HEAD)"
```

This mode reads GitHub’s rendered blob data over HTTPS. It compares the exact source revision, checks that every expression reached a math renderer, and typesets the returned TeX with the repository’s MathJax in Chromium. It does not run GitHub’s proprietary page scripts. On pull requests the job uses the checked-out expressions because the synthetic merge commit may have no public preview. Public pushes check the hosted preview too.

The offline pass loads all HTML in both reading trees with networking disabled. It checks native MathML, KaTeX and MathJax for errors, literal TeX and invisible output. It opens collapsible content, switches framework tabs and answers quiz questions. The [minimum counts](../../tools/reading-math.json) catch disappearing formulas. Change counts only after inspecting the affected pages. Equations baked into images are covered by the image checker for display only. These checks cannot establish mathematical correctness.

## Editing rules

- Use GitHub’s dollar-and-backtick inline syntax, for example $`f^*_{i}`$. Ordinary Markdown can consume emphasis markers and escapes such as percent and hash.
- Put display equations in top-level math fences. Use protected inline expressions inside numbered lists. Keep formulas outside footnotes, link labels and image alt text. Use a caption or linked note instead.
- Put alignment markers inside aligned or matrix environments. Use a literal escaped ampersand if the glyph itself is intended.
- Keep the local math font available to native MathML pages. Check the source, the rendered dimensions and the quiz or tab that reveals each expression.
