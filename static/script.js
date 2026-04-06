document.getElementById('leadForm').addEventListener('submit', async (e) => {
  e.preventDefault();

  const form = e.target;
  const data = {
    industry: form.industry.value,
    company_size: form.company_size.value,
    website_visits: parseInt(form.website_visits.value),
    pricing_page_visits: parseInt(form.pricing_page_visits.value),
    emails_opened: parseInt(form.emails_opened.value),
    demo_requested: form.demo_requested.checked,
    days_since_last_contact: parseInt(form.days_since_last_contact.value)
  };

  const res = await fetch('/score', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  });

  const result = await res.json();

  const resultDiv = document.getElementById('result');
  const circle = document.getElementById('scoreCircle');

  document.getElementById('scoreValue').textContent = result.score;
  document.getElementById('labelText').textContent = result.label;
  document.getElementById('actionText').textContent = '→ ' + result.action;
  circle.style.background = result.color;

  resultDiv.classList.remove('hidden');
});
