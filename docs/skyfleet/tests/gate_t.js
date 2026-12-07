const L = require('./lib.js');
const fleet = JSON.parse(L.fs.readFileSync('/home/user/Rift-smp/docs/skyfleet_info.json'));
(async () => {
  const bot = await L.connect('ExBot5'); await L.sleep(800); await L.q('gamemode survival ExBot5');
  for (const i of [0, 2, 4, 7]) {
    const s = fleet.sites[i], d = s.dir, tx = s.tx + 8192, tz = s.tz + 8192;
    await L.q(`forceload add ${tx - 6} ${tz - 6} ${tx + 6} ${tz + 6}`, 1200);
    for (let k = 0; k < 6; k++) { await L.q(`tp ExBot5 ${tx + d * 6 + 0.5} 77 ${tz - 1 + 0.5}`, 100); await L.sleep(1500); if (Math.abs(bot.entity.position.x - (tx + d * 6 + .5)) < 2) break; }
    bot.setControlState('forward', false);
    bot.look(d > 0 ? Math.PI / 2 : -Math.PI / 2, 0, true);   // facing the tower (west for an east dock)
    bot.setControlState('forward', true); await L.sleep(3500); bot.setControlState('forward', false);
    const p = bot.entity.position;
    const g1 = bot.blockAt(new L.Vec3(tx + d, 77, tz - 1)), g2 = bot.blockAt(new L.Vec3(tx + 2 * d, 78, tz - 1));
    console.log(`${s.name}: walked from the outside through the two gates, now at x ${p.x.toFixed(1)} (shaft centre ${tx + .5}), ${Math.abs(p.x - (tx + .5)) < 1.2 ? 'PASS in the shaft' : 'FAIL'}; gates: ${g1 && g1.name} ${g2 && g2.name}`);
  }
  bot.quit(); process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
