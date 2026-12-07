/* Free browser-only planners. No network requests or persistent storage. */
(() => {
  const tool = document.querySelector('[data-tool]');
  if (!tool) return;
  tool.querySelector('[data-print]').addEventListener('click', () => window.print());
  if (tool.dataset.tool === 'campground') {
    const extras = document.getElementById('packing-extras');
    const input = document.getElementById('packing-extra');
    const update = () => {
      const all = tool.querySelectorAll('input[type=checkbox]');
      const packed = tool.querySelectorAll('input[type=checkbox]:checked').length;
      document.getElementById('packing-progress').textContent = `${packed} of ${all.length} items packed`;
    };
    const add = () => {
      const text = input.value.trim();
      if (!text) { input.focus(); return; }
      const row = document.createElement('div'); row.className = 'packing-extra-row';
      const label = document.createElement('label');
      const checkbox = document.createElement('input'); checkbox.type = 'checkbox';
      label.append(checkbox, document.createTextNode(text));
      const remove = document.createElement('button'); remove.type = 'button'; remove.className = 'remove-row';
      remove.textContent = 'Remove'; remove.setAttribute('aria-label', `Remove ${text}`);
      remove.addEventListener('click', () => { row.remove(); update(); input.focus(); });
      row.append(label, remove); extras.append(row); input.value = ''; input.focus(); update();
    };
    tool.addEventListener('change', update);
    document.getElementById('add-packing-extra').addEventListener('click', add);
    input.addEventListener('keydown', event => { if (event.key === 'Enter') { event.preventDefault(); add(); } });
    tool.querySelector('[data-reset]').addEventListener('click', () => {
      if (!confirm('Clear your checkmarks and extra items? Print first if you want to keep a copy.')) return;
      tool.querySelectorAll('input[type=checkbox]').forEach(c => { c.checked = false; });
      extras.replaceChildren(); input.value = ''; update();
    });
    update();
  }
  if (tool.dataset.tool === 'gifts') {
    const rows = document.getElementById('gift-rows');
    const template = document.getElementById('gift-row-template');
    const money = cents => (cents / 100).toLocaleString('en-US', {style: 'currency', currency: 'USD'});
    const totals = () => {
      let budget = 0, spent = 0, invalid = false;
      rows.querySelectorAll('input[type=number]').forEach(input => {
        const valid = input.validity.valid;
        input.setAttribute('aria-invalid', String(!valid));
        if (!valid) { invalid = true; return; }
        const cents = Math.round(Number(input.value || 0) * 100);
        if (input.name === 'budget') budget += cents; else spent += cents;
      });
      document.getElementById('gift-budget-total').textContent = money(budget);
      document.getElementById('gift-spent-total').textContent = money(spent);
      document.getElementById('gift-balance-label').firstChild.textContent = budget < spent ? 'Over planned budget' : 'Budget left';
      document.getElementById('gift-balance').textContent = money(Math.abs(budget - spent));
      document.getElementById('gift-validation').textContent = invalid ? 'Enter amounts from $0 to $1,000,000, with no more than two decimal places. Totals exclude invalid amounts.' : '';
    };
    const renumber = () => rows.querySelectorAll('fieldset').forEach((row, index) => {
      row.querySelector('legend').textContent = `Gift ${index + 1}`;
      row.querySelector('.remove-row').setAttribute('aria-label', `Remove gift ${index + 1}`);
    });
    const add = (focus = true) => {
      const row = template.content.firstElementChild.cloneNode(true);
      row.querySelector('.remove-row').addEventListener('click', () => {
        row.remove(); renumber(); totals(); document.getElementById('add-gift').focus();
      });
      rows.append(row); renumber(); if (focus) row.querySelector('input').focus();
    };
    document.getElementById('add-gift').addEventListener('click', () => add());
    rows.addEventListener('input', totals);
    tool.querySelector('[data-reset]').addEventListener('click', () => {
      if (!confirm('Clear your gift list? Print first if you want to keep a copy.')) return;
      rows.replaceChildren(); for (let n = 0; n < 4; n++) add(false); totals();
    });
    for (let n = 0; n < 4; n++) add(false);
    totals();
    // Printed values wrap naturally, including long gift ideas.
    const makePrintCopy = () => {
      tool.querySelectorAll('.print-value').forEach(el => el.remove());
      rows.querySelectorAll('input, select').forEach(input => {
        const span = document.createElement('span'); span.className = 'print-value';
        span.textContent = input.value || '—'; input.after(span);
      });
    };
    window.addEventListener('beforeprint', makePrintCopy);
  }
})();
