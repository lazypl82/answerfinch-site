import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync } from 'node:fs';
import test from 'node:test';
import { runInNewContext } from 'node:vm';

const page = readFileSync(new URL('../thank-you.html', import.meta.url), 'utf8');
const [, script] = page.match(/<script>([\s\S]*?)<\/script>/);
const key = 'SYNTHETIC_TEST_KEY_01';
const anotherKey = 'SYNTHETIC_TEST_KEY_02';
const observedFormatKey = '12345678-1234-1234-1234-123456789abc';

function element() {
  return {
    children: [],
    append(...children) { this.children.push(...children); },
    replaceChildren() { this.children.length = 0; },
    setAttribute() {},
    addEventListener(event, callback) { this[event] = callback; },
  };
}

function load(search) {
  const ids = Object.fromEntries(['keys', 'copyStatus', 'licensePanel', 'fallback'].map(id => [id, element()]));
  ids.licensePanel.hidden = true;
  const events = {};
  let address;
  let copied;
  runInNewContext(script, {
    URLSearchParams,
    TextEncoder,
    location: { search },
    history: { replaceState(_state, _title, href) { address = href; } },
    navigator: { clipboard: { async writeText(value) { copied = value; } } },
    addEventListener(event, callback) { events[event] = callback; },
    document: {
      addEventListener(event, callback) { events[event] = callback; },
      createElement: element,
      getElementById(id) { return ids[id]; },
      querySelectorAll() { return ids.keys.children.map(row => row.children[1]); },
    },
  });
  events.DOMContentLoaded();
  return { ids, events, address, copied: () => copied };
}

test('the page CSP allows the inline script', () => {
  const hash = createHash('sha256').update(script).digest('base64');
  assert.ok(page.includes(`script-src 'sha256-${hash}'`));
});

test('the CSP allows exactly the local inline presentation', () => {
  const [, style] = page.match(/<style>([\s\S]*?)<\/style>/);
  const hash = createHash('sha256').update(style).digest('base64');
  assert.ok(page.includes(`style-src 'sha256-${hash}'`));
  assert.ok(page.includes("connect-src 'none'"));
  assert.ok(!style.includes("url("));
});

const cases = [
  ['subscription', `?subscription_id=sub_example&status=active&license_key=${key}`, [key]],
  ['one-time payment', `?payment_id=pay_example&status=succeeded&license_key=${key}`, [key]],
  ['pending with a usable key', `?subscription_id=sub_example&status=pending&license_key=${key}`, []],
  ['missing key', '?subscription_id=sub_example&status=active', []],
  ['missing subscription and payment IDs', `?status=active&license_key=${key}`, []],
  ['direct visit', '', []],
  ['observed subscription redirect', `?subscription_id=sub_example&payment_id=pay_example&status=active&license_key=${observedFormatKey}&email=shopper%40example.test`, [observedFormatKey]],
  ['succeeded with both IDs', `?payment_id=pay_example&subscription_id=sub_example&status=succeeded&license_key=${key}`, [key]],
  ['active with payment ID only', `?payment_id=pay_example&status=active&license_key=${key}`, [key]],
  ['succeeded with subscription ID only', `?subscription_id=sub_example&status=succeeded&license_key=${key}`, [key]],
  ['blank IDs', `?subscription_id=%20&payment_id=&status=active&license_key=${key}`, []],
  ['key only', `?license_key=${key}`, []],
  ['repeated unrelated names', `?subscription_id=sub_example&status=active&email=%ZZ&email=opaque&license_key=${key}`, [key]],
  ['repeated key parameter and encoded comma', `?subscription_id=sub_example&status=active&license_key=${key}%2C${anotherKey}&license_key=${key}`, [key, anotherKey]],
  ['ASCII space after an encoded comma', `?subscription_id=sub_example&status=active&license_key=${key}%2C%20${anotherKey}`, [key, anotherKey]],
  ['ASCII spaces at the ends of keys', `?subscription_id=sub_example&status=active&license_key=%20${key}%20%2C%20${anotherKey}%20`, [key, anotherKey]],
  ['invalid key beside a usable key', `?subscription_id=sub_example&status=active&license_key=invalid%21&license_key=${key}`, [key]],
  ['unsupported key characters', '?subscription_id=sub_example&status=active&license_key=SYNTHETIC_TEST%21KEY_01', []],
  ['key with a trailing line break', `?subscription_id=sub_example&status=active&license_key=${key}%0A`, []],
  ['key outside the length limits', `?subscription_id=sub_example&status=active&license_key=${'K'.repeat(15)}&license_key=${'K'.repeat(201)}`, []],
];

for (const [name, query, expectedKeys] of cases) {
  test(name, async () => {
    const { ids, address, events, copied } = load(query);
    assert.equal(address, '/thank-you.html');
    assert.equal(ids.licensePanel.hidden, expectedKeys.length === 0);
    assert.deepEqual(ids.keys.children.map(row => row.children[1].value), expectedKeys);
    for (const [index, row] of ids.keys.children.entries()) {
      const button = row.children[2];
      assert.equal(button.textContent, 'Copy key');
      await button.click();
      assert.equal(copied(), expectedKeys[index]);
    }
    events.pagehide();
    assert.deepEqual(ids.keys.children, []);
    assert.equal(ids.licensePanel.hidden, true);
    assert.equal(ids.fallback.hidden, false);
  });
}
