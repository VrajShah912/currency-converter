async function loadCurrencies(){
  const res = await fetch('/api/currencies');
  const js = await res.json();
  const list = js.currencies;
  const base = document.getElementById('base');
  const target = document.getElementById('target');
  list.forEach(c => {
    const opt = new Option(`${c.id} — ${c.currencyName}`, c.id);
    base.append(opt.cloneNode(true));
    target.append(opt);
  });
  base.value = 'USD' in list.map(l=>l.id) ? 'USD' : list[0].id;
  target.value = 'EUR' in list.map(l=>l.id) ? 'EUR' : list[1].id;
}

document.getElementById('convert-form').addEventListener('submit', async (e)=>{
  e.preventDefault();
  const base = document.getElementById('base').value;
  const target = document.getElementById('target').value;
  const amount = document.getElementById('amount').value;
  const res = await fetch('/api/convert', {
    method: 'POST',
    headers: {'Content-Type': 'application/json'},
    body: JSON.stringify({base, target, amount})
  });
  const js = await res.json();
  if (res.ok) {
    document.getElementById('result-text').innerText = `${js.amount} ${js.base} = ${js.converted.toFixed(4)} ${js.target} (rate: ${js.rate})`;
    document.getElementById('result').style.display = 'block';
  } else {
    document.getElementById('result-text').innerText = js.detail || 'An error occurred';
    document.getElementById('result').className = 'alert alert-danger';
    document.getElementById('result').style.display = 'block';
  }
});

window.addEventListener('load', loadCurrencies);
