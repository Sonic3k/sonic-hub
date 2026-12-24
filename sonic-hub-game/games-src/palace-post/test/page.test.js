/* The page the portal serves is the one these sources make, and it asks for nothing from anywhere else. */
import test from 'node:test'; import assert from 'node:assert/strict'; import fs from 'node:fs'; import vm from 'node:vm';
import { page, SERVED } from '../build.js';
const made = await page(), bare = made.replace(/url\(data:[^)]*\)/g, '');
test('the served page is up to date (if not: npm run build)', () => { assert(fs.existsSync(SERVED), 'it has never been built'); assert(fs.readFileSync(SERVED, 'utf8') === made, 'the served page is behind its sources'); });
test('nothing was left to fill in, and the script can be read', () => { assert(!/\/\*(STYLE|SCRIPT)\*\//.test(made)); for (const m of made.matchAll(/<script[^>]*>([\s\S]*?)<\/script>/g)) new vm.Script(m[1]); assert(made.includes('"game":"palace-post"')); });
test('it carries everything it needs', () => { assert(!/<(script|link|img)[^>]+(src|href)=["']https?:/i.test(bare)); assert(!/@import|url\(["']?https?:/i.test(bare)); assert.equal((made.match(/@font-face/g) || []).length, 5); });
