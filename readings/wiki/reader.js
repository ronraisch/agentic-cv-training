(() => {
  "use strict";
  const { stage, goal, title, root: prefix } = document.currentScript.dataset;
  document.body.dataset.reading = location.pathname
    .split("/")
    .pop()
    .replace(/\.html$/, "");
  const body = document.body;
  const article = document.querySelector("main") || body;
  const make = (tag, text, className) => {
    const node = document.createElement(tag);
    if (text) node.textContent = text;
    if (className) node.className = className;
    return node;
  };
  const link = (label, target) => {
    const a = make("a", label);
    a.href = target;
    return a;
  };
  const button = (label, action) => {
    const b = make("button", label);
    b.type = "button";
    b.onclick = action;
    return b;
  };
  body.classList.add("wiki");
  const bar = make("header", "", "bar");
  const rail = make("aside", "", "rail");
  const meter = make("div", "", "meter");
  const menu = button("Sections", () =>
    toggle(!rail.classList.contains("open")),
  );
  function toggle(open) {
    rail.classList.toggle("open", open);
    menu.setAttribute("aria-expanded", String(open));
  }
  rail.id = "wiki-sections";
  menu.className = "menu";
  menu.setAttribute("aria-controls", rail.id);
  toggle(false);
  const isReference = stage === "Reference";
  if (isReference) article.classList.add("sphinx");
  const root = isReference ? "../../" : prefix || "";
  const index = link("All readings", root + "README.html");
  const themeKey = "research-library-theme";
  const theme = button("", () => {
    applyTheme(body.dataset.theme === "dark" ? "light" : "dark");
    try {
      localStorage.setItem(themeKey, body.dataset.theme);
    } catch {}
  });
  theme.className = "theme-switch";
  function applyTheme(mode) {
    const dark = mode !== "light";
    body.dataset.theme = dark ? "dark" : "light";
    theme.textContent = dark ? "☀ Light" : "☾ Dark";
    theme.setAttribute(
      "aria-label",
      dark ? "Switch to light mode" : "Switch to dark mode",
    );
  }
  let saved;
  try {
    saved = localStorage.getItem(themeKey);
  } catch {}
  applyTheme(saved);
  // file URLs may have separate storage per document. Carry the preference
  // through same-tab navigation without changing shared URLs or anchors.
  const pending = new URLSearchParams(location.search).get("readingTheme");
  if (pending === "light" || pending === "dark") {
    applyTheme(pending);
    try {
      localStorage.setItem(themeKey, pending);
      const clean = new URL(location.href);
      clean.searchParams.delete("readingTheme");
      history.replaceState(history.state, "", clean);
    } catch {}
  }
  document.addEventListener("click", (e) => {
    const a = e.target.closest("a[href]");
    if (
      !a ||
      a.target ||
      e.defaultPrevented ||
      e.metaKey ||
      e.ctrlKey ||
      e.shiftKey ||
      e.altKey
    )
      return;
    if (typeof a.href !== "string") return;
    const dest = new URL(a.href);
    if (
      location.protocol !== "file:" ||
      dest.protocol !== "file:" ||
      dest.pathname === location.pathname ||
      !dest.pathname.endsWith(".html") ||
      dest.pathname.includes("/learn-git/")
    )
      return;
    e.preventDefault();
    dest.searchParams.set("readingTheme", body.dataset.theme);
    location.assign(dest.href);
  });
  index.style.marginRight = "auto";
  const changeSize = (delta) => {
    const size = parseFloat(getComputedStyle(body).fontSize);
    body.style.setProperty(
      "--size",
      Math.min(26, Math.max(15, size + delta)) + "px",
    );
  };
  const smaller = button("A−", () => changeSize(-1));
  const larger = button("A+", () => changeSize(1));
  smaller.setAttribute("aria-label", "Decrease text size");
  larger.setAttribute("aria-label", "Increase text size");
  bar.append(
    make("strong", "Research library"),
    make("span", stage, "stage"),
    index,
    menu,
    smaller,
    larger,
    theme,
    meter,
  );
  // Keep controls after the article in the DOM so native lesson scripts can
  // still bind to their own first input or button.
  body.append(bar, rail);
  if (document.getElementById("quarto-content")) {
    const book = link("Browse and search the full book", "index.html");
    book.className = "wiki-book";
    article.prepend(book);
  }
  for (const formula of article.querySelectorAll('math[display="inline"]')) {
    if (formula.closest(".katex, mjx-container, svg")) continue;
    const wrap = make("span", "", "wiki-formula");
    formula.before(wrap);
    wrap.append(formula);
  }
  if (goal) {
    const intro = make("div", "", "objective");
    intro.append(make("b", stage + "  /  Learning goal"), goal);
    let heading = article.querySelector("h1") || document.querySelector("h1");
    if (!heading) {
      heading = make("h1", title || document.title);
      if (article === body)
        document
          .querySelector('nav[aria-label="Reading order"]')
          .after(heading);
      else article.prepend(heading);
    }
    heading.after(intro);
  }
  if (stage === "Reading index") {
    const search = make("input");
    search.type = "search";
    search.placeholder = "Find a reading by title or topic";
    search.setAttribute("aria-label", search.placeholder);
    const items = [...article.querySelectorAll("p")].filter(
      (p) => p.querySelector("a") && p.innerText.includes(" · Source"),
    );
    const results = make("div", "", "wiki-results");
    results.hidden = true;
    const count = make("span", "");
    count.setAttribute("role", "status");
    const box = make("div", "", "wiki-search");
    box.append(search, count);
    article.querySelector("h1").after(box, results);
    search.oninput = () => {
      let stageName = "",
        group = "";
      const query = search.value.trim().toLowerCase();
      results.replaceChildren();
      results.hidden = !query;
      for (const node of article.children) {
        if (node.tagName === "H2") {
          stageName = node.textContent;
          group = "";
        }
        if (node.tagName === "H3") group = node.textContent;
        if (
          items.includes(node) &&
          query &&
          [node.textContent, stageName, group]
            .join(" ")
            .toLowerCase()
            .includes(query)
        ) {
          const a = node.querySelector("a");
          const row = make("p");
          row.append(
            link(a.textContent, a.getAttribute("href")),
            make("small", stageName + " / " + group),
          );
          results.append(row);
        }
      }
      count.textContent = query
        ? results.childElementCount + " of " + items.length
        : items.length + " readings";
      if (query && !results.childElementCount)
        results.append("No match. Try a shorter title or a stage name.");
    };
    search.oninput();
  }
  const headings = [...article.querySelectorAll("h1,h2,h3,[data-toc]")].filter(
    (h) =>
      (!h.closest("details") || body.dataset.reading === "ml-scaling") &&
      !h.closest(".playground-container, .modal, .bar, nav"),
  );
  const major = headings.filter((h) => h.tagName === "H1");
  let sections =
    major.length > 3
      ? major
      : headings.filter((h) => h.tagName !== "H3" || headings.length < 18);
  if (!sections.length)
    sections = [...document.querySelectorAll("h1")].slice(0, 1);
  rail.append(make("strong", "On this page"));
  const entries = sections.map((h, i) => {
    if (!h.id) h.id = "wiki-section-" + i;
    const item = link(
      h.dataset.toc ||
        h.textContent
          .trim()
          .replace(/^Section \d+ — /, "")
          .replace(/[¶#]$/, "") ||
        title ||
        document.title,
      "#" + h.id,
    );
    if (h.matches("h3,dt.sig")) item.classList.add("subsection");
    item.onclick = (event) => {
      for (
        let parent = h.closest("details");
        parent;
        parent = parent.parentElement.closest("details")
      )
        parent.open = true;
      toggle(false);
      // The Git simulator owns its URL fragment.
      if (location.pathname.endsWith("/visual-git.html")) {
        event.preventDefault();
        h.scrollIntoView();
      }
    };
    rail.append(item);
    return item;
  });
  let active = -1;
  function progress() {
    const max = document.documentElement.scrollHeight - innerHeight;
    meter.style.width =
      (max > 0 ? Math.min(100, (100 * scrollY) / max) : 100) + "%";
    const i = Math.max(
      0,
      sections.findLastIndex(
        (h) => h.getClientRects().length && h.getBoundingClientRect().top < 120,
      ),
    );
    if (active !== i) {
      entries[active]?.removeAttribute("aria-current");
      entries[i]?.setAttribute("aria-current", "location");
      active = i;
    }
  }
  addEventListener("scroll", progress, { passive: true });
  new ResizeObserver(progress).observe(body);
  addEventListener("keydown", (e) => {
    if (e.key === "Escape") toggle(false);
  });
  const dialog = make("dialog", "", "wiki-reference");
  const close = button("Close", () => dialog.close());
  function open(title, zoom = false) {
    dialog.classList.toggle("zoom", zoom);
    dialog.setAttribute("aria-label", title);
    dialog.replaceChildren(close);
    dialog.showModal();
  }
  dialog.onclick = (e) => {
    if (e.target === dialog) dialog.close();
  };
  for (const img of article.querySelectorAll("img")) {
    if (
      img.closest(
        "a,button,summary,dialog,[role=button],.playground-container,svg",
      ) ||
      img.onclick ||
      img.hasAttribute("onclick") ||
      img.hasAttribute("tabindex")
    )
      continue;
    const name = img.alt || "Figure";
    img.dataset.wikiZoom = "";
    img.tabIndex = 0;
    img.setAttribute("role", "button");
    img.setAttribute("aria-label", "Enlarge " + name);
    img.onclick = () => {
      open(name, true);
      const full = make("img");
      full.src = img.currentSrc || img.src;
      full.alt = name;
      dialog.append(full, link("Open at original size", full.src));
    };
    img.onkeydown = (e) => {
      if (["Enter", " "].includes(e.key)) {
        e.preventDefault();
        img.click();
      }
    };
  }

  // A local explanation should answer the question that prompted the click.
  const references = [
    ...(window.readingRelated || []),
    [
      "learngitbranching.js.org",
      "Play the lessons locally. Your browser stores solved levels on this device.",
      "learn-git/index.html",
      "Learn Git Branching",
    ],
    [
      "DecisionBoundaryDisplay",
      "The colors show predictions across a grid of possible feature pairs. Compare the shape of the colored regions before and after scaling.",
      "ml-scaling.html#give-a-unit-of-distance-a-meaning",
      "scikit-learn DecisionBoundaryDisplay",
    ],
    [
      "matplotlib.org",
      "The plotting functions set up panels and colors. The same classes should keep their colors across both plots.",
      "ml-scaling.html#give-a-unit-of-distance-a-meaning",
      "Matplotlib",
    ],
    [
      "pandas.pydata.org",
      "A DataFrame stores labeled columns. Selecting proline and hue keeps the same rows but restricts the distance calculation to two features.",
      "gentle-visual-intro-to-data-analysis-python-pandas.html",
      "pandas DataFrame",
    ],
    [
      "numpy.logspace",
      "Each step multiplies the previous value by a fixed ratio. For example, three evenly spaced powers of ten from 0 to 2 give 1, 10 and 100.",
      "ml-scaling.md",
      "numpy logspace",
    ],
    [
      "git-scm.com",
      "Compare the changed files with the staged snapshot. A commit records the staged content. Later edits stay in the working tree until you stage them.",
      "research-git.html",
      "Pro Git recording changes",
    ],
    [
      "onlywei.github.io",
      "The six command sandboxes are already on this page. Use the game for guided practice.",
      "learn-git/index.html",
      "Wei Wang Explain Git with D3",
    ],
    [
      "dictionary-of-ai-coding",
      "The course definition beside this link is available offline. Compare the tool request with its returned evidence in the opening diagram.",
      "ai-coding-dictionary.html#does-the-model-know-what-is-in-your-repository",
      "Matt Pocock AI coding dictionary",
    ],
    [
      "mattpocock/skills",
      "Check with your lead which version is installed. Inspect the instructions and the tool trace before trusting the result.",
      "../docs/reference/SKILLS_STAGE1.md",
      "Matt Pocock skills GitHub",
    ],
    [
      "aihero.dev",
      "For a concrete example, compare a vague crop specification with a reproducible off-by-one error in the local skills guide.",
      "matt-pocock-skills.html#start-with-one-decision",
      "AI Hero Matt Pocock skills",
    ],
    [
      "skimage.filters.sobel",
      "A vertical boundary changes intensity across columns. Compare that response with a horizontal edge, where intensity changes across rows.",
      "1-image-filters.html#sobel-edge-filter",
      "scikit-image Sobel horizontal vertical filters",
    ],
    [
      "rank_filters",
      "Rank filters order values in a neighborhood. A median ignores an isolated extreme when the surrounding pixels agree.",
      "1-image-filters.html#median-filter",
      "scikit-image rank filters examples",
    ],
    [
      "pull/2647",
      "Cycle spinning shifts the input, denoises it, undoes the shift and averages several results to reduce sensitivity to alignment.",
      "1-image-filters.html#further-reading",
      "scikit-image cycle spinning denoising",
    ],
    [
      "scikit-image.org",
      "Compare the noise inside a coin with the sharpness of its rim. A more uniform interior can come at the cost of a blurred outline.",
      "1-image-filters.html#denoising-filters",
      "scikit-image restoration denoising examples",
    ],
    [
      "skimage-tutorials",
      "The complete local article contains the figures and numerical results. Turn on Python examples to inspect the implementation.",
      "1-image-filters.md",
      "scikit-image tutorials 1 image filters notebook",
    ],
    [
      "opencv/opencv",
      "Compare a single cutoff with a threshold computed in a neighborhood. Look at the shaded part of the document.",
      "thresholding.html#adaptive-thresholding",
      "OpenCV image thresholding Otsu adaptive",
    ],
    [
      "robots.ox.ac.uk",
      "Start with the two-view diagrams. For depth, follow the same point into the triangulation experiment.",
      "part2-reconstruction-and-estimation.html#triangulation",
      "Zisserman Pollefeys CVPR 2003 multiple view geometry tutorial",
    ],
    [
      "cs.unc.edu",
      "Review the projective ambiguity before interpreting a reconstruction in meters.",
      "part2-reconstruction-and-estimation.html#projective-ambiguity",
      "Marc Pollefeys tutorial 3D reconstruction",
    ],
    [
      "StandardScaler",
      "Subtract each training mean and divide by its training standard deviation. Reuse these statistics on new samples.",
      "ml-scaling.html#give-a-unit-of-distance-a-meaning",
      "scikit-learn StandardScaler",
    ],
    [
      "PCA.html",
      "PCA finds orthogonal directions that capture variance. Standardization changes which features dominate that variance.",
      "principal-component-analysis.html",
      "scikit-learn PCA",
    ],
    [
      "KNeighborsClassifier",
      "Neighbors vote using distances in the feature space you chose. Changing one unit can change those votes.",
      "cs231n-classification.html",
      "scikit-learn KNeighborsClassifier",
    ],
    [
      "train_test_split",
      "Split before fitting any preprocessing. Keep related samples together when testing on new people or cameras.",
      "hyperparameters-and-model-validation.html",
      "scikit-learn train test split",
    ],
    [
      "make_pipeline",
      "Fit preprocessing inside each training fold so validation statistics cannot leak into the fit.",
      "02-numerical-pipeline-introduction.html",
      "scikit-learn make_pipeline",
    ],
    [
      "LogisticRegressionCV",
      "Cross-validation selects the regularization strength. Evaluate the chosen model on an untouched test set.",
      "logistic-regression.html",
      "scikit-learn LogisticRegressionCV",
    ],
    [
      "metrics.",
      "Accuracy counts correct labels. Log loss also penalizes misplaced confidence, especially when the true class gets very low probability.",
      "metrics-classification.html",
      "scikit-learn accuracy score log loss",
    ],
    [
      "wine",
      "Each row is a wine sample. Compare proline and hue before interpreting which samples are close.",
      "ml-scaling.html",
      "scikit-learn wine dataset",
    ],
    [
      "plot_scaling_importance",
      "The original example with plots and code is included under the reference disclosure at the end of this page.",
      "ml-scaling.md",
      "scikit-learn importance of feature scaling",
    ],
  ];
  const copies = [
    ...(window.readingCopies || []),
    ["git-scm.com/book/", "git"],
    ["github.com/mattpocock/dictionary-of-ai-coding/", "dictionary"],
    ["github.com/mattpocock/skills", "skills"],
    ["sklearn.preprocessing.StandardScaler.html", "scaler"],
    ["sklearn.decomposition.PCA.html", "pca"],
    ["plot_denoise.html", "denoise"],
    ["plot_rank_filters.html", "rank"],
  ];
  // Some book templates clone navigation items after page load.
  // Delegate the click so cloned links keep their reference options.
  const external = 'a[href^="http"]:not([role=tab],[data-bs-toggle])';
  for (const anchor of document.querySelectorAll(external)) {
    anchor.classList.add("external");
  }
  document.addEventListener("click", (event) => {
    const a = event.target.closest(external);
    if (
      !a ||
      dialog.contains(a) ||
      typeof a.href !== "string" ||
      event.defaultPrevented ||
      event.metaKey ||
      event.ctrlKey ||
      event.shiftKey ||
      event.altKey
    )
      return;
    event.preventDefault();
    const url = new URL(a.href);
    const copy = copies.find(([pattern]) => a.href.includes(pattern))?.[1];
    // scikit-learn uses browser text fragments for individual estimator
    // settings. Prefer stable parameter anchors in the saved API docs.
    const param = url.hash.match(/^#:~:text=([a-zA-Z0-9_]+),/);
    const direct =
      copy === "dictionary" ||
      window.readingCopies?.some(([, name]) => name === copy);
    const fragment = param ? "#param-" + param[1] : direct ? url.hash : "";
    const localCopy =
      copy && !location.pathname.endsWith("/references/" + copy + ".html")
        ? root + "wiki/references/" + copy + ".html" + fragment
        : "";
    const sibling =
      stage === "Reading index" &&
      a.textContent.trim() === "Source" &&
      a.closest("p")?.querySelector('a:not([href^="http"])');
    const match = sibling
      ? [
          "",
          "The reading index includes a local edition of this source.",
          sibling.getAttribute("href"),
          sibling.textContent + " " + url.hostname,
        ]
      : references.find(([part]) => a.href.includes(part));
    const description = a.querySelector(".param-doc-description");
    const label = description && param ? param[1] : a.textContent.trim();
    const term = a.closest("li")?.querySelector("strong")?.textContent || "";
    const query = param
      ? "scikit-learn " +
        url.pathname.split("/").pop().replace(".html", "") +
        " " +
        label
      : !match && label.length < 5
        ? url.hostname + " " + url.pathname.split("/").pop()
        : match
          ? match[3] +
            " " +
            (term || (match[0] === "matplotlib.org" ? label : ""))
          : url.hostname +
            " " +
            (label.startsWith("http") ? url.pathname.split("/").pop() : label);
    open("Reference options");
    dialog.append(
      make("strong", term || label),
      make(
        "p",
        localCopy
          ? "The reference is saved in this library."
          : match
            ? match[1]
            : "This optional reference is online. Use the search terms below when you have a connection.",
      ),
    );
    if (localCopy) dialog.append(link("Open offline reference", localCopy));
    if (description) {
      // The notebook includes a full help page in a hidden tooltip. Keep
      // its line breaks, and leave the API link above even long descriptions.
      const content = description.cloneNode(true);
      for (const br of content.querySelectorAll("br")) br.replaceWith("\n");
      dialog.append(make("p", content.textContent.trim(), "parameter-help"));
    }
    if (match && new URL(root + match[2], location.href).href !== location.href)
      dialog.append(link("Read related material offline", root + match[2]));
    dialog.append(
      make("p", "Search for"),
      make("code", query.trim()),
      link("Open original online ↗", a.href),
    );
  });
  body.append(dialog);
})();
