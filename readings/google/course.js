'use strict';

// All grading runs locally. The check questions preserve Google's answer flags and explanations.
for (const form of document.querySelectorAll('form.check')) {
  const entries = [...form.querySelectorAll('input')];
  const result = form.querySelector('.result');
  function clearFeedback() {
    result.textContent = '';
    for (const entry of entries) {
      const row = entry.closest('.choice');
      row.classList.remove('right', 'wrong');
      row.querySelector('.feedback').hidden = true;
    }
  }
  form.addEventListener('reset', clearFeedback);
  form.addEventListener('change', clearFeedback);
  form.addEventListener('submit', event => {
    event.preventDefault();
    clearFeedback();
    if (!entries.some(entry => entry.checked)) {
      result.textContent = 'Choose an answer first.';
      return;
    }
    const complete = entries.every(entry => entry.checked === (entry.dataset.ok === '1'));
    for (const entry of entries) {
      if (!complete && !entry.checked) continue;
      const row = entry.closest('.choice');
      row.classList.add(entry.dataset.ok === '1' ? 'right' : 'wrong');
      row.querySelector('.feedback').hidden = false;
    }
    result.textContent = complete ? 'Correct.' : 'Try again. Check for any missing or incorrect choices.';
  });
}

for (const slides of document.querySelectorAll('.slides')) {
  for (const button of slides.querySelectorAll('button')) {
    button.addEventListener('click', () => {
      for (const slide of slides.children) slide.hidden = !slide.hidden;
      slides.querySelector(':scope > :not([hidden]) button').focus({preventScroll: true});
    });
  }
}

for (const button of document.querySelectorAll('.watch')) {
  button.addEventListener('click', () => {
    const player = document.createElement('iframe');
    player.title = button.closest('figure').querySelector('a').textContent;
    player.src = 'https://www.youtube-nocookie.com/embed/' + button.parentElement.dataset.video;
    player.allowFullscreen = true;
    button.replaceWith(player);
  });
}

// Locally derived final answers, separate from the hosted assessment and badge service.
const quiz = document.querySelector('#final');
if (quiz) {
  const keys = [
    [value => value === '0', 'Weight is learned from the training examples.'],
    [value => Number(value) === 4 || value === 'four', 'Four input features give four weights. The sale price is the label.'],
    [value => Math.abs(Number(value) - 0.8) < 1e-9 || ['4/5', '8/10'].includes(value),
      'Eight errors are zero. The other two are +2 and −2. Their squares sum to 8, so the mean is 8 ÷ 10 = 0.8.'],
    [value => value === '0', 'The learning rate scales each gradient step.'],
    [value => value === '1', 'A learning rate that is too small can make the loss decrease very slowly.']
  ];
  const result = quiz.querySelector('.result');
  const items = [...quiz.querySelectorAll('fieldset')];
  function clearGrades() {
    result.textContent = '';
    for (const item of items) {
      item.classList.remove('right', 'wrong');
      item.querySelector('.grade').hidden = true;
    }
  }
  quiz.addEventListener('reset', clearGrades);
  quiz.addEventListener('input', clearGrades);
  quiz.addEventListener('submit', event => {
    event.preventDefault();
    clearGrades();
    let score = 0;
    const answers = new FormData(quiz);
    items.forEach((item, i) => {
      const answer = answers.get('q' + (i + 1)).trim().toLowerCase().replace(/\s+/g, '');
      const [check, reason] = keys[i];
      const correct = check(answer);
      if (correct) score += 1;
      item.classList.add(correct ? 'right' : 'wrong');
      const grade = item.querySelector('.grade');
      grade.textContent = (correct ? 'Correct. ' : 'Incorrect. ') + reason;
      grade.hidden = false;
    });
    result.textContent = score + ' / 5 · ' + (score >= 4 ? 'Passed' : 'Review your answers and try again.');
    result.focus();
  });
}
