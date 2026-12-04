const L = require('./lib.js');
const d = JSON.parse(L.fs.readFileSync(L.EX + '/disp.json'));
(async () => {
  const bot = await L.connect('ExBot4'); await L.sleep(800);
  await L.q('gamemode creative ExBot4');
  const [x, y, z, f] = d[0];
  await L.q(`forceload add ${x} ${z}`, 1500);
  await L.q('kill @e[type=tnt]', 200);
  await L.q(`tp ExBot4 ${x + 0.5} ${y + 3} ${z + 0.5}`, 200); await L.sleep(1500);
  try { bot.creative.startFlying(); } catch (e) {}
  const btn = bot.blockAt(new L.Vec3(x, y + 1, z));
  let err = '';
  try { await bot.activateBlock(btn); } catch (e) { err = String(e.message || e); }
  await L.sleep(600);
  const t = await L.q('execute if entity @e[type=minecraft:tnt]', 300);
  const fire = await L.q('execute if entity @e[type=minecraft:small_fireball]', 300);
  console.log('button:', btn && btn.name, '| primed TNT entity present:', /passed/i.test(t) && !/failed/i.test(t), '| fireball present:', /passed/i.test(fire) && !/failed/i.test(fire), err);
  const p = await L.q('data get block ' + x + ' ' + y + ' ' + z + ' Items', 300);
  console.log(p.trim().slice(-200));
  bot.quit(); process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
