import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from check_reading_math import check_math  # noqa: E402
from format_reading import github_math, pandoc_math  # noqa: E402


def test_github_math_preserves_tex_and_code():
    tex = r"q_1(t) = \sum_{i=1}^{t} P(i) \quad \& \quad q_2(t)"
    code = "```bash\necho $$\n```"
    original = f"$$\n{tex}\n$$\n\n{code}\n\n" + r"Set $\{x,y\}$."
    safe = github_math(original)
    assert f"```math\n{tex}\n```" in safe
    assert code in safe and r"$`\{x,y\}`$" in safe
    assert github_math(safe) == safe
    assert pandoc_math(safe) == original
    check_math(safe, "sample")
    with pytest.raises(ValueError):
        check_math(original, "sample")


def test_nested_display_and_matrix():
    tex = r"\begin{bmatrix}1 & 2 \\ 3 & 4\end{bmatrix}"
    safe = github_math(f"    $${tex}$$")
    assert safe.startswith("    ```math") and f"    {tex}" in safe
    check_math(safe, "nested")
