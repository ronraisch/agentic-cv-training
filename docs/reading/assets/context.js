// The same projections and row convention as the printed NumPy example.
const lab = document.querySelector('#context');
const [position, gain, causal] = lab.querySelectorAll('select,input');
const tokens = ['river', 'bank', 'flooded'];
const keys = [[1,0],[0,1],[-1,0]];
const pair = v => '(' + v.map(n => n.toFixed(3)).join(', ') + ')';
function inspectRow() {
  const i = position.selectedIndex;
  const [a,b] = keys[i];
  const scores = keys.map(([x,y],j) =>
    causal.checked && j > i ? -Infinity : gain.value * (b*x+a*y)/Math.SQRT2);
  const exp = scores.map(s => Math.exp(s - Math.max(...scores)));
  const total = exp.reduce((x,y) => x+y);
  const result = [0,0];
  exp.forEach((e,j) => {
    const weight = e/total;
    const [x,y] = keys[j];
    const part = [2*x*weight,y*weight];
    const cells = lab.querySelectorAll('tbody tr')[j].cells;
    cells[1].textContent = Number.isFinite(scores[j]) ? scores[j].toFixed(3) : 'masked';
    cells[2].style.setProperty('--w',100*weight+'%');
    cells[2].textContent = weight.toFixed(3);
    cells[3].textContent = pair(part);
    part.forEach((n,k) => result[k] += n);
  });
  lab.querySelector('output').textContent =
    tokens[i]+' · gain ×'+gain.value+' · sum '+pair(result);
}
lab.addEventListener('input',inspectRow);
inspectRow();
