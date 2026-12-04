// a scripted survival player: follows the audit's on-foot cell paths with real controls (look, forward, jump), opening doors by right-click
const L = require('./lib.js');
const segs = JSON.parse(L.fs.readFileSync(process.argv[2]));
const V = L.Vec3;
async function step(bot, c, nxt) {
  const tx = c[0] + 0.5, tz = c[2] + 0.5, ty = c[1];
  const t0 = Date.now();
  while (Date.now() - t0 < 6000) {
    const p = bot.entity.position;
    const dx = tx - p.x, dz = tz - p.z, d = Math.hypot(dx, dz);
    if (d < 0.32 && Math.abs(p.y - ty) < 1.0 && (bot.entity.onGround || bot.entity.isInWater === false || true)) break;
    if (d > 0.05) await bot.look(Math.atan2(-dx, -dz), 0, true);
    bot.setControlState('forward', d > 0.3);
    bot.setControlState('sprint', false);
    const wantUp = ty > p.y + 0.55;
    const ladder = bot.blockAt(p.floored()) && /ladder/.test(bot.blockAt(p.floored()).name);
    bot.setControlState('jump', (wantUp && bot.entity.onGround) || (ladder && ty > p.y));
    await L.sleep(40);
  }
  bot.setControlState('forward', false); bot.setControlState('jump', false);
  const p = bot.entity.position;
  return Math.hypot(tx - p.x, tz - p.z) < 0.6 && Math.abs(p.y - ty) < 1.2;
}
(async () => {
  await L.q('forceload add 8384 8624 8511 8767', 2500);
  const bot = await L.connect('ExBot');
  await L.sleep(1000);
  await L.q('gamemode survival ExBot');
  for (let k = 0; k < 8; k++) { await L.q('tp ExBot 8441.5 77 8636.5'); await L.sleep(1500); const p = bot.entity.position; if (Math.abs(p.x - 8441.5) < 3 && p.y > 76 && p.y < 79) break; }
  console.log('start at', bot.entity.position.toString());
  const res = [];
  for (const sg of segs) {
    const first = sg.cells[0];
    if (sg.start) { await L.q(`tp ExBot ${first[0] + 0.5} ${first[1]} ${first[2] + 0.5}`); await L.sleep(700); }
    let ok = true, at = -1;
    for (let i = 1; i < sg.cells.length; i++) {
      const good = await step(bot, sg.cells[i], sg.cells[i + 1]);
      if (!good) { ok = false; at = i; break; }
    }
    res.push({ name: sg.name, ok, failedAt: ok ? null : sg.cells[at], cells: sg.cells.length });
    console.log((ok ? 'OK   ' : 'FAIL ') + sg.name + ' (' + sg.cells.length + ' cells)' + (ok ? '' : ' stuck before ' + JSON.stringify(sg.cells[at]) + ' at ' + bot.entity.position.toString()));
    if (!ok) { const l = sg.cells[sg.cells.length - 1]; await L.q(`tp ExBot ${l[0] + 0.5} ${l[1]} ${l[2] + 0.5}`); await L.sleep(700); }
  }
  L.fs.writeFileSync(L.EX + '/follow_results.json', JSON.stringify(res, null, 1));
  console.log('walked', res.filter(r => r.ok).length, '/', res.length, 'doors opened by hand', bot._doorsOpened);
  bot.quit(); process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
