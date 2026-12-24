// Keep a visible landmark in place when prose above it disappears or returns.
(() => {
  const button = document.createElement('button');
  button.className = 'skim-toggle';
  button.textContent = 'Skim';
  button.title = 'Show only headings, illustrations and comparison grids';
  button.setAttribute('aria-pressed', 'false');
  document.body.append(button);

  const main = document.querySelector('main');
  const landmarks = 'h2, h3, img, .comparison';
  function toggle(target) {
    const anchor = target || [...main.querySelectorAll(landmarks)].find(node => {
      const box = node.getBoundingClientRect();
      return box.height && box.bottom > 0 && !node.closest('.self-check, details, .challenge');
    });
    const before = anchor?.getBoundingClientRect().top;
    const skim = document.body.classList.toggle('skimming');
    button.setAttribute('aria-pressed', String(skim));
    button.textContent = skim ? 'Read in full' : 'Skim';
    button.title = skim ? 'Restore all text and exercises' : 'Show headings and visuals';
    if (anchor && scrollY > 0) {
      const top = target ? 24 : Math.min(before, innerHeight * 0.4);
      scrollBy({top: anchor.getBoundingClientRect().top - top, behavior: 'instant'});
    }
  }

  button.addEventListener('click', () => toggle());
  main.addEventListener('click', event => {
    if (!document.body.classList.contains('skimming') || event.target.closest('a')) return;
    const item = event.target.closest(landmarks);
    if (item) toggle(item);
  });
  document.addEventListener('keydown', event => {
    if (event.key === 'Escape' && document.body.classList.contains('skimming')) toggle();
  });
})();
