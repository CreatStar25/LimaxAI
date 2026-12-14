import assert from 'node:assert/strict'
import test from 'node:test'
import { blogLanguageRedirect } from '../src/lib/detect-locale.ts'

test('negotiated Blog entry preserves referral parameters and is never cached', () => {
  for (const [language, target] of [
    ['zh-Hant, en;q=0.4','zh-tw'], ['en-US, zh-CN;q=0.3','en'],
    ['ja;q=0, de;q=0.3','de'], ['unknown','en'],
  ]) {
    const response = blogLanguageRedirect(new Request('https://blog.limaxai.com/?ref=launch', {
      headers: { 'Accept-Language': language },
    }))
    assert.equal(response.status, 302)
    assert.equal(response.headers.get('Location'), `https://blog.limaxai.com/${target}/blog/?ref=launch`)
    assert.equal(response.headers.get('Vary'), 'Accept-Language')
    assert.match(response.headers.get('Cache-Control'), /no-store/)
    assert.equal(response.headers.get('CDN-Cache-Control'), 'no-store')
  }
})
