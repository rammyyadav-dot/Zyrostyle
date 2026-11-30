// Cloudflare Pages Function: POST /api/enquiry
// Forwards website enquiries to the webhook in the LEAD_WEBHOOK_URL secret.
// It reports success only when the webhook accepted the enquiry.
const REQUIRED = ['name', 'company', 'phone', 'email', 'service', 'goals'];
const OPTIONAL = ['website', 'budget'];

const reply = (status, message) => new Response(JSON.stringify({ ok: status === 200, message }), {
  status, headers: { 'Content-Type': 'application/json', 'Cache-Control': 'no-store' },
});

export async function onRequestPost({ request, env }) {
  const origin = request.headers.get('Origin');
  if (origin && origin !== new URL(request.url).origin) return reply(403, 'Forbidden');
  if (Number(request.headers.get('Content-Length') || 0) > 20000) return reply(413, 'Too large');
  let form;
  try { form = await request.formData(); } catch (_) { return reply(400, 'Invalid form'); }
  if (form.get('company_url')) return reply(400, 'Invalid form'); // honeypot
  const lead = {};
  for (const key of [...REQUIRED, ...OPTIONAL]) lead[key] = String(form.get(key) || '').trim().slice(0, 2000);
  if (REQUIRED.some((key) => !lead[key])) return reply(400, 'Missing required fields');
  if (!env.LEAD_WEBHOOK_URL) return reply(503, 'Form delivery is not configured');
  lead.received_at = new Date().toISOString();
  try {
    const res = await fetch(env.LEAD_WEBHOOK_URL, {
      method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(lead),
    });
    if (!res.ok) return reply(502, 'Delivery failed');
  } catch (_) {
    return reply(502, 'Delivery failed');
  }
  return reply(200, 'Received');
}
