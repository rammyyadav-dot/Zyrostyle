// Run: node scripts/test_enquiry.mjs
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
const source = readFileSync(new URL('../functions/api/enquiry.js', import.meta.url), 'utf8');
const { onRequestPost } = await import('data:text/javascript,' + encodeURIComponent(source));

const good = { name: 'A', company: 'B', phone: '9999999999', email: 'a@b.in', service: 'SEO', goals: 'Leads' };
const env = { LEAD_WEBHOOK_URL: 'https://hook.example' };
async function post(fields, environment, upstream = 200, headers = {}) {
  const form = new FormData();
  for (const [k, v] of Object.entries(fields)) form.set(k, v);
  globalThis.fetch = async () => new Response('', { status: upstream });
  const request = new Request('https://zyrostyle.com/api/enquiry', { method: 'POST', body: form, headers });
  return (await onRequestPost({ request, env: environment })).status;
}
assert.equal(await post(good, env), 200);
assert.equal(await post(good, {}), 503);
assert.equal(await post(good, env, 500), 502);
assert.equal(await post({ ...good, email: '' }, env), 400);
assert.equal(await post({ ...good, company_url: 'spam' }, env), 400);
assert.equal(await post(good, env, 200, { Origin: 'https://other.example' }), 403);
console.log('enquiry function: 6 checks passed');
