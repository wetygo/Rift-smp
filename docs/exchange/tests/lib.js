const mineflayer = require('mineflayer');
const { pathfinder, Movements, goals } = require('mineflayer-pathfinder');
const fs = require('fs');
const EX = '/tmp/claude-0/-home-user-Rift-smp/c0c70918-fd99-5a53-b0c8-00ee66e581e0/scratchpad/ex';
const FIFO = EX + '/srv/cmd.fifo', LOG = EX + '/srv/server.log';
const sleep = ms => new Promise(r => setTimeout(r, ms));
function cmd(c) { fs.appendFileSync(FIFO, c + '\n'); }
async function q(c, wait = 500) {            // console command, returns the new log text
  const n = fs.statSync(LOG).size; cmd(c); await sleep(wait);
  return fs.readFileSync(LOG, 'utf8').slice(n);
}
async function connect(name = 'ExBot') {
  const bot = mineflayer.createBot({ host: '127.0.0.1', port: 25565, username: name, version: '1.21.11', auth: 'offline', hideErrors: false });
  bot.loadPlugin(pathfinder);
  await new Promise((res, rej) => { bot.once('spawn', res); bot.once('error', rej); bot.once('kicked', e => rej(new Error('kicked ' + JSON.stringify(e)))); });
  for (const b of bot.registry.blocksArray) if (/_door$/.test(b.name) && !/iron/.test(b.name)) { b.boundingBox = 'empty'; }   // an (opened) wooden door does not block a 0.6 wide player: the bot opens them by hand below
  const doorIds = new Set(bot.registry.blocksArray.filter(b => /_door$/.test(b.name) && !/iron/.test(b.name)).map(b => b.id));
  bot._doorsOpened = 0; const lastTry = new Map();
  setInterval(() => {                                     // like a player: right-click a closed door that is right in front of you
    try {
      const p = bot.entity.position;
      for (let dx = -2; dx <= 2; dx++) for (let dz = -2; dz <= 2; dz++) for (let dy = 0; dy <= 1; dy++) {
        const b = bot.blockAt(p.offset(dx, dy, dz));
        if (b && doorIds.has(b.type) && b.getProperties().open === false && b.getProperties().half === 'lower' && b.position.distanceTo(p.offset(0, 1, 0)) < 2.6) { const k = b.position.toString(); if (Date.now() - (lastTry.get(k) || 0) < 1800) continue; lastTry.set(k, Date.now()); bot.activateBlock(b).catch(() => {}); bot._doorsOpened++; return; }
      }
    } catch (e) {}
  }, 120);
  const mv = new Movements(bot);
  mv.canDig = false; mv.allow1by1towers = false; mv.allowParkour = false; mv.allowSprinting = true; mv.canOpenDoors = true;
  bot.pathfinder.setMovements(mv);
  bot.pathfinder.thinkTimeout = 15000;
  return bot;
}
const Vec3 = require('vec3');
async function rawgoto(bot, goal, ms) {
  const t0 = Date.now();
  const p = bot.pathfinder.goto(goal);
  const to = new Promise((_, rej) => setTimeout(() => rej(new Error('timeout')), ms));
  try { await Promise.race([p, to]); } catch (e) { bot.pathfinder.setGoal(null); await sleep(250); return { ok: false, err: String(e.message || e), t: Date.now() - t0 }; }
  return { ok: true, err: '', t: Date.now() - t0 };
}
// open every closed wooden door within r blocks by hand (right click), walking up to it first; returns how many were opened
async function openDoors(bot, r = 12) {
  let n = 0;
  const ids = ['dark_oak_door', 'spruce_door', 'oak_door', 'birch_door'].map(x => bot.registry.blocksByName[x].id);
  for (let round = 0; round < 6; round++) {
    const cands = bot.findBlocks({ matching: ids, maxDistance: r, count: 40 }).map(p => bot.blockAt(p)).filter(b => b && b.getProperties().open === false && b.getProperties().half === 'lower');
    if (!cands.length) break;
    cands.sort((a, b) => a.position.distanceTo(bot.entity.position) - b.position.distanceTo(bot.entity.position));
    const b = cands[0];
    if (bot.entity.position.distanceTo(b.position) > 3.5) {
      const rr = await rawgoto(bot, new goals.GoalNear(b.position.x, b.position.y, b.position.z, 2), 15000);
      if (!rr.ok) { bot.pathfinder.setGoal(null); }
    }
    try { await bot.activateBlock(bot.blockAt(b.position)); n++; await sleep(150); } catch (e) {}
    const again = bot.blockAt(b.position);
    if (again && again.getProperties().open === false) { try { await bot.activateBlock(again); } catch (e) {} }
    if (round > 3) break;
  }
  return n;
}
async function goto(bot, x, y, z, ms = 60000) {
  const t0 = Date.now();
  let opened = 0;
  for (let attempt = 0; attempt < 5; attempt++) {
    const r = await rawgoto(bot, new goals.GoalBlock(x, y, z), Math.max(8000, ms - (Date.now() - t0)));
    const pos = bot.entity.position;
    const ok = r.ok && Math.floor(pos.x) === x && Math.floor(pos.z) === z && Math.abs(pos.y - y) < 1.2;
    if (ok) return { ok, err: '', t: Date.now() - t0, doors: opened };
    if (/timeout/.test(r.err)) return { ok: false, err: r.err, t: Date.now() - t0, doors: opened };
    const o = await openDoors(bot, 14); opened += o;
    if (!o && attempt >= 1) return { ok: false, err: r.err + ' ended at ' + pos.floored(), t: Date.now() - t0, doors: opened };
  }
  return { ok: false, err: 'gave up', t: Date.now() - t0, doors: opened };
}
// goto with door waypoints: route through the door cells nearest to the target first (the planner sometimes stalls in front of an opened door)
async function gotoVia(bot, x, y, z, ms = 60000) {
  let r = await goto(bot, x, y, z, Math.min(ms, 25000));
  if (r.ok) return r;
  const ids = bot.registry.blocksArray.filter(b => /_door$/.test(b.name) && !/iron/.test(b.name)).map(b => b.id);
  const tgt = new Vec3(x, y, z);
  const ds = bot.findBlocks({ matching: ids, maxDistance: 64, count: 400, point: tgt }).map(p => bot.blockAt(p)).filter(b => b && b.getProperties().half === 'lower' && b.position.distanceTo(tgt) < 14);
  ds.sort((a, b) => a.position.distanceTo(tgt) - b.position.distanceTo(tgt));
  for (const d of ds.slice(0, 3)) {
    const w = await goto(bot, d.position.x, d.position.y, d.position.z, 20000);
    if (!w.ok) continue;
    r = await goto(bot, x, y, z, 20000);
    if (r.ok) { r.via = d.position.toString(); return r; }
  }
  return r;
}
module.exports = { mineflayer, goals, fs, EX, sleep, cmd, q, connect, goto, rawgoto, openDoors, Vec3, gotoVia };
