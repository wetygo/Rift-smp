const L = require('./lib.js');
const info = JSON.parse(L.fs.readFileSync(process.argv[2]));
const out = { machines: [], extras: [] };
const V = (p) => new L.Vec3(p[0], p[1], p[2]);
function parseItems(txt) {
  const items = {}; const re = /\{[^{}]*\}/g; let m; const body = txt.slice(txt.indexOf('Items'));
  while ((m = re.exec(body))) { const o = m[0]; const id = /id:\s*"([^"]+)"/.exec(o); const c = /count:\s*(\d+)/.exec(o) || /Count:(\d+)b/.exec(o); const sl = /Slot:(\d+)b/.exec(o); if (id) { items[id[1]] = (items[id[1]] || 0) + (c ? +c[1] : 1); } }
  return items;
}
async function blockItems(p) { return parseItems(await L.q(`data get block ${p[0]} ${p[1]} ${p[2]}`, 350)); }
async function deposit(bot, p, name, n) {
  const b = bot.blockAt(V(p)); const c = await bot.openContainer(b);
  const it = bot.registry.itemsByName[name.replace('minecraft:', '')];
  await c.deposit(it.id, null, n); await L.sleep(200); c.close(); await L.sleep(200);
}
async function withdrawAll(bot, p) {
  const b = bot.blockAt(V(p)); const c = await bot.openContainer(b); let got = {};
  for (const it of c.containerItems()) { await c.withdraw(it.type, null, it.count); got[it.name] = (got[it.name] || 0) + it.count; }
  await L.sleep(200); c.close(); await L.sleep(200); return got;
}
(async () => {
  await L.q('forceload add 8384 8624 8511 8767', 2500);
  const bot = await L.connect('ExBot');
  await L.sleep(1000);
  await L.q('gamemode survival ExBot'); for (let k = 0; k < 8; k++) { await L.q('tp ExBot 8441.5 77 8636.5'); await L.sleep(1500); const p = bot.entity.position; if (Math.abs(p.x - 8441.5) < 3 && p.y > 76 && p.y < 79) break; }
  const M = info.machines.filter(m => m.kind !== 'farm');
  const N = 8;
  // ---- cycle 1: feed + fuel by hand (real container clicks, survival), then wait
  for (const m of M) {
    await L.q(`clear ExBot`);
    await L.q(`give ExBot ${m.recipe[0]} ${N}`); await L.q(`give ExBot minecraft:coal 2`);
    const r = await L.gotoVia(bot, m.stand[0], m.stand[1], m.stand[2], 60000);
    console.log(m.name, 'stand', r.ok ? 'OK' : 'FAIL ' + r.err);
    m.standOk = r.ok;
    await deposit(bot, m.feed, m.recipe[0], N); await deposit(bot, m.fuel, 'minecraft:coal', 2);
    console.log('  loaded', m.name, 'feed', JSON.stringify(await blockItems(m.feed)), 'fuel', JSON.stringify(await blockItems(m.fuel)));
  }
  const t0 = Date.now(); let lit = {};
  let done = false;
  while (!done && Date.now() - t0 < 200000) {
    await L.sleep(10000); done = true;
    for (const m of M) {
      const o = await blockItems(m.out); const n = o[m.recipe[1]] || 0; m.progress = n;
      const rr = await L.q(`execute if block ${m.furnace.join(' ')} minecraft:${m.kind}[lit=true]`, 250); if (/passed/.test(rr)) lit[m.name] = true;
      if (n < N) done = false;
    }
    console.log('  t+' + Math.round((Date.now() - t0) / 1000) + 's', M.map(m => m.name.split(' ').slice(-1)[0] + ':' + m.progress).join(' '));
  }
  // ---- collect outputs by hand
  for (const m of M) {
    await L.gotoVia(bot, m.stand[0], m.stand[1], m.stand[2], 60000);
    const got = await withdrawAll(bot, m.out);
    const ok = (got[m.recipe[1].replace('minecraft:', '')] || 0) === N && Object.keys(got).length === 1;
    const feedLeft = await blockItems(m.feed); const furn = await blockItems(m.furnace);
    out.machines.push({ name: m.name, kind: m.kind, input: m.recipe[0], expected: m.recipe[1], count: got, cycle1_ok: ok, sawLit: !!lit[m.name], feedLeft, furnaceLeft: furn });
    console.log((ok ? 'PASS ' : 'FAIL ') + m.name, JSON.stringify(got), 'lit seen', !!lit[m.name], 'feed left', JSON.stringify(feedLeft));
  }
  // ---- cycle 2: reset / repeat with fuel already inside the line (only the feed barrel is refilled)
  for (const m of M) {
    await L.q(`give ExBot ${m.recipe[0]} 4`);
    await L.gotoVia(bot, m.stand[0], m.stand[1], m.stand[2], 60000);
    await deposit(bot, m.feed, m.recipe[0], 4);
  }
  const t1 = Date.now();
  while (Date.now() - t1 < 80000) { await L.sleep(10000); }
  for (const m of M) {
    await L.gotoVia(bot, m.stand[0], m.stand[1], m.stand[2], 60000);
    const got = await withdrawAll(bot, m.out); const want = 4;
    const ok = (got[m.recipe[1].replace('minecraft:', '')] || 0) === want;
    out.machines.find(x => x.name === m.name).cycle2_ok = ok; out.machines.find(x => x.name === m.name).cycle2 = got;
    console.log((ok ? 'PASS ' : 'FAIL ') + m.name + ' cycle 2', JSON.stringify(got));
  }
  L.fs.writeFileSync(L.EX + '/machine_results.json', JSON.stringify(out, null, 1));
  bot.quit(); process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
