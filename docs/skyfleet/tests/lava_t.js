const L = require('./lib.js');
const D = '/home/user/Rift-smp/docs/';
const lava = JSON.parse(L.fs.readFileSync(D + 'lava_windows.json'));
const V = (p) => new L.Vec3(p[0], p[1], p[2]);
const FV = { east: [1, 0], west: [-1, 0], south: [0, 1], north: [0, -1] };
const R = []; const rec = (n, ok, d) => { R.push({ name: n, ok, detail: d }); console.log((ok ? 'PASS ' : 'FAIL ') + n + (d ? '  ' + d : '')); };
async function isLava(c) { const t = await L.q(`execute if block ${c[0]} ${c[1]} ${c[2]} minecraft:lava`, 120); return /passed/i.test(t) && !/failed/i.test(t); }
(async () => {
  await L.q('tick rate 20', 200);
  const pick = process.argv[2] ? process.argv[2].split(',').map(Number) : [0, 8, 10];
  const bot = await L.connect('ExBot3'); await L.sleep(800);
  await L.q('gamemode creative ExBot3');
  for (const wi of pick) {
    const w = lava[wi]; if (!w) continue;
    const name = `${w.building} #${w.n}`;
    await L.q(`forceload add ${w.disp[0] - 8} ${w.disp[2] - 8} ${w.disp[0] + 8} ${w.disp[2] + 8}`, 1500);
    const f = FV[w.facing]; const b = w.button;
    for (let k = 0; k < 6; k++) { await L.q(`tp ExBot3 ${b[0] + 0.5 + f[0] * 1.0} ${b[1] - 1.2} ${b[2] + 0.5 + f[1] * 1.0}`, 100); await L.sleep(1200); if (bot.entity.position.distanceTo(V(b)) < 3) break; }
    const bb = bot.blockAt(V(b));
    const top = w.channel[w.channel.length - 1], mid = w.channel[0];
    const before = await isLava(top);
    let err = '';
    try { await bot.lookAt(V(b).offset(0.5, 0.5, 0.5)); await bot.activateBlock(bb); } catch (e) { err = String(e.message || e); }
    await L.sleep(14000);
    const on1 = await isLava(top), on2 = await isLava(mid);
    rec(`lava window ${name}: first button press fills the channel with lava`, !before && on1 && on2, `button=${bb && bb.name} before=${before} top=${on1} bottom=${on2} ${err}`);
    try { await bot.activateBlock(bot.blockAt(V(b))); } catch (e) { err = String(e.message || e); }
    await L.sleep(16000);
    const off1 = await isLava(top), off2 = await isLava(mid);
    rec(`lava window ${name}: second press picks the lava up again`, !off1 && !off2, `top=${off1} bottom=${off2} ${err}`);
  }
  L.fs.writeFileSync(L.EX + '/lava_results.json', JSON.stringify(R, null, 1));
  console.log('SUMMARY', R.filter(r => r.ok).length + '/' + R.length); bot.quit(); process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
