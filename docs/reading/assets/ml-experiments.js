// Each lab recomputes its small data set from the selected value. No hidden state.
(() => {
  const fmt = x => x !== 0 && Math.abs(x) < .0005 ? x.toExponential(2) : Number(x.toFixed(3));
  const sum = xs => xs.reduce((a, b) => a + b, 0);
  function boost(rounds) {
    const xs = [.2, .3, .4, .6, .7, .9];
    const ys = [-1, -1, 1, -1, 1, 1];
    let weights = xs.map(() => 1/6);
    let score = 0;
    let last = 'Equal weights';
    for (let i = 0; i < rounds; i++) {
      const error = cut => sum(xs.map((x,j) =>
        (x >= cut) === (ys[j] === 1) ? 0 : weights[j]));
      const cut = error(.35) <= error(.65) ? .35 : .65;
      const e = error(cut);
      const vote = .5 * Math.log((1-e)/e);
      weights = weights.map((w,j) => w * Math.exp(
        -vote * ys[j] * (xs[j] >= cut ? 1 : -1)));
      const total = sum(weights);
      weights = weights.map(w => w / total);
      score += .55 >= cut ? vote : -vote;
      last = 'Cut ' + cut + ' · weighted error ' + fmt(e) + ' · vote ' + fmt(vote);
    }
    return ['Round ' + rounds + ' · ' + last + ' · total score at 0.55 = ' + fmt(score),
            xs.map((x,i) => ['Box ' + x, weights[i]])];
  }
  function step(rate) {
    const gaps = Array.from({length:5}, (_,i) => (1-4*rate)**i);
    return ['η = ' + rate + ' · multiplier ' + fmt(1-4*rate) +
      ' · final loss ' + fmt(2*gaps[4]**2), gaps.map((g,i) => ['Gap ' + i,g])];
  }
  function rank(k) {
    const hits = sum([1,0,1,0,1].slice(0,k));
    return ['Top ' + k + ' · ' + hits + ' true · ' + (k-hits) + ' false' +
      (k ? '' : ' · precision undefined with no alerts'),
      [...(k ? [['Precision',hits/k]] : []),['Recall',hits/3]]];
  }
  function bootstrap(index) {
    const ids = [9,3,1].map(d => Math.floor((index-1)/d)%3);
    const values = ids.map(i => [2,1,-4][i]);
    const cams = ids.map(i => 'ABC'[i]);
    return ['Draw ' + index + ' · ' + cams.join('') + ' · mean improvement (positive = fewer errors) ' +
      fmt(sum(values)/3) + ' cars', values.map((v,i) => ['Camera ' + cams[i],v])];
  }
  function prior(percent) {
    const p = percent/100;
    const boundary = 6 + Math.log((1-p)/p)/4;
    const truck = p * Math.exp(1.6) / (1-p + p * Math.exp(1.6));
    return [percent + '% trucks · boundary ' + fmt(boundary) +
      ' m · at 6.4 m choose ' + (truck > .5 ? 'truck' : 'car'),
      [['P(car)',1-truck],['P(truck)',truck]]];
  }
  function means(n) {
    const xs = [0,2,3,8,9];
    let a = 0, b = 3;
    for (let i = 0; i < n; i++) {
      const mid = (a+b)/2;
      const left = xs.filter(x => x <= mid), right = xs.filter(x => x > mid);
      a = sum(left)/left.length;
      b = sum(right)/right.length;
    }
    const mid = (a+b)/2;
    return [n + (n === 1 ? ' update · centers ' : ' updates · centers ') + fmt(a) + ', ' + fmt(b) +
      ' · next boundary ' + fmt(mid), xs.map(x => [x <= mid ? 'Left' : 'Right',x])];
  }
  function labels(limit) {
    const chosen = [];
    for (const id of ['A1','A2','A3','A4','B1','C1']) {
      if (chosen.filter(x => x[0] === id[0]).length < limit) chosen.push(id);
      if (chosen.length === 3) break;
    }
    return ['Limit ' + limit + ' · select ' + chosen.join(', '),
      ['A','B','C'].map(id => ['Track ' + id,chosen.filter(x => x[0] === id).length])];
  }
  function gp(seconds) {
    const r = Math.exp(-(seconds**2) / 2);
    return [seconds + ' s · correlation ' + fmt(r) + ' · offsets in metres',
      [['Mean',2*r],['Std. dev.',Math.sqrt(1-r*r)]]];
  }
  const labs = {boost,step,rank,bootstrap,prior,means,labels,gp};
  const scales = {boost:.5,step:4,rank:1,bootstrap:4,prior:1,means:9,labels:3,gp:2};
  for (const form of document.querySelectorAll('.ml-experiment')) {
    const kind = form.dataset.kind;
    function render() {
      const [message, rows] = labs[kind](Number(form.querySelector('input').value));
      const out = form.querySelector('output');
      out.replaceChildren(message);
      const signed = kind === 'step' || kind === 'bootstrap';
      for (const [title,value] of rows) {
        const row = document.createElement('span');
        const track = document.createElement('i');
        const bar = document.createElement('i');
        const width = Math.abs(value) / scales[kind] * (signed ? 50 : 100);
        bar.style.width = width + '%';
        if (signed) {
          track.className = 'signed';
          bar.style.left = (value < 0 ? 50-width : 50) + '%';
          if (value < 0) bar.className = 'negative';
        }
        track.append(bar);
        row.append(title + ' ',track,' ' + fmt(value));
        out.append(row);
      }
    }
    form.addEventListener('input',render);
    form.addEventListener('reset',() => requestAnimationFrame(render));
    render();
  }
})();
