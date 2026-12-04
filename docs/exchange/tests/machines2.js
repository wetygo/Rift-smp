const L = require('./lib.js');
const info = JSON.parse(L.fs.readFileSync(process.argv[2]));
const V = (p) => new L.Vec3(p[0], p[1], p[2]);
const R = []; const rec = (name, ok, detail) => { R.push({ name, ok, detail }); console.log((ok ? 'PASS ' : 'FAIL ') + name + (detail ? '  ' + detail : '')); };
function parseItems(txt) { const items = {}; const re = /\{[^{}]*\}/g; let m; const body = txt.slice(txt.indexOf('Items')); while ((m = re.exec(body))) { const o = m[0]; const id = /id:\s*"([^"]+)"/.exec(o); const c = /count:\s*(\d+)/.exec(o); if (id) items[id[1].replace('minecraft:', '')] = (items[id[1].replace('minecraft:', '')] || 0) + (c ? +c[1] : 1); } return items; }
const bi = async (p) => parseItems(await L.q(`data get block ${p[0]} ${p[1]} ${p[2]}`, 400));
async function deposit(bot, p, name, n) { const c = await bot.openContainer(bot.blockAt(V(p))); await c.deposit(bot.registry.itemsByName[name].id, null, n); await L.sleep(200); c.close(); await L.sleep(250); }
async function take(bot, p, name) { const c = await bot.openContainer(bot.blockAt(V(p))); let n = 0; for (const it of c.containerItems()) if (!name || it.name === name) { await c.withdraw(it.type, null, it.count); n += it.count; } await L.sleep(200); c.close(); await L.sleep(250); return n; }
const go = async (bot, p) => { const r = await L.gotoVia(bot, p[0], p[1], p[2], 60000); console.log('  go', p.join(','), r.ok ? 'ok' : 'FAIL ' + r.err); return r; };
(async () => {
  await L.q('forceload add 8384 8624 8511 8767', 2500);
  const bot = await L.connect('ExBot2'); await L.sleep(1000);
  await L.q('gamemode survival ExBot2');
  for (let k = 0; k < 8; k++) { await L.q('tp ExBot2 8441.5 77 8636.5'); await L.sleep(1500); const p = bot.entity.position; if (Math.abs(p.x - 8441.5) < 3 && p.y > 76 && p.y < 79) break; }
  const M = info.machines.filter(m => m.kind !== 'farm'); const byName = n => M.find(m => m.name.includes(n));
  // ---- A: output barrel completely full -> line stalls, nothing is lost / deleted; emptying the barrel resumes it
  for (const nm of (process.env.SKIPAB ? [] : ['kitchen smoker', 'GLASS'])) {
    const m = byName(nm); await L.q('clear ExBot2'); await L.q(`give ExBot2 ${m.recipe[0]} 3`);
    for (let i = 0; i < 27; i++) await L.q(`item replace block ${m.out.join(' ')} container.${i} with minecraft:cobblestone 64`, 40);
    await go(bot, m.stand); await L.q('give ExBot2 minecraft:coal 2'); await deposit(bot, m.fuel, 'coal', 2); await deposit(bot, m.feed, m.recipe[0].replace('minecraft:', ''), 3);
    await L.sleep(m.kind === 'smoker' ? 25000 : 45000);
    const barrel = await bi(m.out), hop = await bi([m.out[0], m.out[1] + 1, m.out[2]]), fur = await bi(m.furnace);
    const res = m.recipe[1].replace('minecraft:', '');
    const held = (hop[res] || 0) + (fur[res] || 0);
    rec(`full-output stall: ${m.name}`, (barrel.cobblestone || 0) === 27 * 64 && !(barrel[res]) && held === 3, `barrel cobble ${barrel.cobblestone} result in barrel ${barrel[res] || 0}, held in hopper+furnace ${held}`);
    const took = await take(bot, m.out, 'cobblestone'); await L.sleep(12000);
    const b2 = await bi(m.out);
    rec(`full-output recovery: ${m.name}`, (b2[res] || 0) === 3 && took === 27 * 64, `took ${took} cobble, output now ${JSON.stringify(b2)}`);
    await take(bot, m.out);
  }
  // ---- B: fuel runs out -> furnace stops with feed left; adding coal resumes
  if (!process.env.SKIPAB) {
    const m = byName('GLASS'); await L.q('clear ExBot2'); await L.q(`give ExBot2 ${m.recipe[0]} 8`); await L.q('give ExBot2 minecraft:stick 1');
    for (const q of [m.out, m.feed, m.fuel, [m.out[0], m.out[1] + 1, m.out[2]], m.furnace]) await L.q(`data modify block ${q.join(' ')} Items set value []`, 60);
    await go(bot, m.stand); await deposit(bot, m.fuel, 'stick', 1); await deposit(bot, m.feed, 'sand', 8);
    await L.sleep(60000);
    const o = await bi(m.out), f = await bi(m.furnace), fe = await bi(m.feed);
    const made = o.glass || 0; const left = (f.sand || 0) + (fe.sand || 0);
    rec('fuel-out: glass line stops when the fuel is gone', made >= 0 && made < 8 && left > 0 && made + left === 8, `made ${made}, feed left ${left}`);
    await L.q('give ExBot2 minecraft:coal 1'); await deposit(bot, m.fuel, 'coal', 1); await L.sleep(90000);
    const o2 = await bi(m.out); rec('fuel-out: adding coal resumes the line', (o2.glass || 0) === 8, `output ${JSON.stringify(o2)}`); await take(bot, m.out);
  }
  // ---- C: beds
  {
    await L.q('time set night'); const bed = info.dest.find(d => d[0] === 'suite G01 bed'); await L.q(`tp ExBot2 ${bed[1] + 0.5} ${bed[2]} ${bed[3] + 0.5}`); await L.sleep(2500);
    const b = bot.findBlock({ matching: bot.registry.blocksArray.filter(x => /_bed$/.test(x.name)).map(x => x.id), maxDistance: 3 });
    let ok = false, why = '';
    try { await bot.sleep(b); await L.sleep(7000); ok = bot.isSleeping; why = 'sleep accepted'; } catch (e) { why = String(e.message || e); }
    await L.sleep(3000); const t = await L.q('time query daytime', 300);
    rec('bed: survival player can sleep (suite G01) and the night is skipped', /sleep accepted/.test(why) && /time is (\d+)/.test(t) && +/time is (\d+)/.exec(t)[1] < 6000, why + ' | ' + t.trim().split('\n').pop());
    try { await bot.wake(); } catch (e) {}
    const up = info.dest.find(d => d[0] === 'suite U05 bed'); await L.q(`tp ExBot2 ${up[1] + 0.5} ${up[2]} ${up[3] + 0.5}`); await L.sleep(2500);
    const b2 = bot.findBlock({ matching: bot.registry.blocksArray.filter(x => /_bed$/.test(x.name)).map(x => x.id), maxDistance: 3 }); let ok2 = false, w2 = '';
    await L.q('time set night'); try { await bot.sleep(b2); await L.sleep(1500); ok2 = true; w2 = 'sleep accepted'; } catch (e) { w2 = String(e.message || e); }
    rec('bed: upstairs suite U05', ok2, w2); try { await bot.wake(); } catch (e) {}
    await L.q('time set day');
  }
  // ---- D: suite storage
  {
    const g = info.dest.find(d => d[0] === 'suite G01 bed'); await go(bot, [g[1], g[2], g[3]]);
    const cont = bot.findBlocks({ matching: bot.registry.blocksArray.filter(x => x.name === 'barrel' || x.name === 'chest').map(x => x.id), maxDistance: 8, count: 6 });
    let got = 0, tried = 0; await L.q('clear ExBot2');
    for (const p of cont) { try { const c = await bot.openContainer(bot.blockAt(p)); tried++; for (const it of c.containerItems()) { await c.withdraw(it.type, null, it.count); got += it.count; } await L.sleep(150); c.close(); await L.sleep(250); } catch (e) {} }
    let rt = false; try { await L.q('give ExBot2 minecraft:bread 5'); const pp = cont[0]; await deposit(bot, [pp.x, pp.y, pp.z], 'bread', 5); const back = await take(bot, [pp.x, pp.y, pp.z], 'bread'); rt = back === 5; } catch (e) { console.log('rt err', e.message); }
    rec('suite storage: containers open, items can be stored and taken back (G01)', tried > 0 && rt, `${tried} containers opened (stock taken ${got}), store/retrieve round trip ${rt}`);
  }
  // ---- E: greenhouse farmland: moisture, growth, harvest
  {
    await L.q('tp ExBot2 8426.5 77 8682.5'); await L.sleep(3000);
    const fl = bot.findBlocks({ matching: bot.registry.blocksByName.farmland.id, maxDistance: 64, count: 600, point: V([8426, 76, 8700]) }).filter(p => p.x >= 8416 && p.x <= 8436 && p.z >= 8678 && p.z <= 8722);
    let moist = 0, planted = 0; const kinds = {};
    for (const p of fl) { const b = bot.blockAt(p);  const up = bot.blockAt(p.offset(0, 1, 0)); if (up && /wheat|carrots|potatoes|beetroots/.test(up.name)) { planted++; kinds[up.name] = (kinds[up.name] || 0) + 1; } }
    const samp = fl.filter((_, i) => i % 8 === 0); for (const p of samp) { const r = await L.q(`execute if block ${p.x} ${p.y} ${p.z} minecraft:farmland[moisture=7]`, 60); if (/passed/.test(r)) moist++; }
    rec('greenhouse: farmland is fully moist and planted', fl.length > 0 && moist === samp.length && planted >= fl.length * 0.9, `${fl.length} farmland, ${moist}/${samp.length} sampled moist (server-side), ${planted} planted ${JSON.stringify(kinds)}`);
    await L.q('clear ExBot2');
    const cropsAll = bot.findBlocks({ matching: ['wheat', 'carrots', 'potatoes', 'beetroots'].map(n => bot.registry.blocksByName[n].id), maxDistance: 40, count: 400, point: V([8426, 77, 8700]) });
    let matureSrv = 0; const sm = cropsAll.filter((_, i) => i % 6 === 0);
    for (const p of sm) { const b = bot.blockAt(p); const a = b.name === 'beetroots' ? 3 : 7; const r = await L.q(`execute if block ${p.x} ${p.y} ${p.z} minecraft:${b.name}[age=${a}]`, 60); if (/passed/.test(r)) matureSrv++; }
    rec('greenhouse: crops are mature on arrival (server-side sample)', sm.length > 20 && matureSrv === sm.length, `${matureSrv}/${sm.length} sampled crops at full age`);
    // harvest by hand: walk is proven by the route test; stand on the lane and break the nearest crop in survival
    await L.q('tp ExBot2 8420.5 77 8693.5'); await L.sleep(2500);
    const near = bot.findBlock({ matching: ['wheat', 'carrots', 'potatoes', 'beetroots'].map(n => bot.registry.blocksByName[n].id), maxDistance: 4 });
    let ok = false, why = 'no crop in reach';
    if (near) { try { await bot.dig(near); await L.sleep(1000); const pp = bot.entity.position; await L.q(`tp ExBot2 ${pp.x} ${pp.y} ${pp.z}`, 50); await L.sleep(3000); const inv = bot.inventory.items().map(i => i.name + ':' + i.count).join(','); ok = bot.inventory.items().length > 0; why = near.name + ' -> ' + inv; } catch (e) { why = String(e.message || e); } }
    rec('greenhouse: crop harvested by hand in survival (drops picked up)', ok, why);
    // growth: reset one crop of each kind to age 0 on the real farmland and let random ticks run
    const test = []; for (const nm of ['wheat', 'carrots', 'potatoes', 'beetroots']) { const p = cropsAll.find(q => bot.blockAt(q).name === nm); if (p) { test.push([nm, p]); await L.q(`setblock ${p.x} ${p.y} ${p.z} minecraft:${nm}[age=0]`, 60); } }
    await L.q('gamerule minecraft:random_tick_speed 3000'); await L.sleep(25000); await L.q('gamerule minecraft:random_tick_speed 3');
    let grew = 0, det = [];
    for (const [nm, p] of test) { let a = -1; for (let k = 0; k <= 7; k++) { const r = await L.q(`execute if block ${p.x} ${p.y} ${p.z} minecraft:${nm}[age=${k}]`, 60); if (/passed/.test(r)) a = k; } det.push(nm + ' age ' + a); if (a > 0) grew++; }
    rec('greenhouse: replanted crops grow on the moist farmland (random ticks)', test.length === 4 && grew === 4, det.join(', '));
  }
  L.fs.writeFileSync(L.EX + '/machine_results2.json', JSON.stringify(R, null, 1));
  console.log('SUMMARY', R.filter(r => r.ok).length + '/' + R.length); bot.quit(); process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
