// sky fleet live tests (server console driven): bubble elevators (items), chute+bus -> sorter intake, lava windows, mail posts
const L = require('./lib.js');
const fs = L.fs;
const D = '/home/user/Rift-smp/docs/';
const fleet = JSON.parse(fs.readFileSync(D + 'skyfleet_info.json'));
const lava = JSON.parse(fs.readFileSync(D + 'lava_windows.json'));
const posts = JSON.parse(fs.readFileSync(D + 'mail_posts.json'));
const R = []; const rec = (n, ok, d) => { R.push({ name: n, ok, detail: d }); console.log((ok ? 'PASS ' : 'FAIL ') + n + (d ? '  ' + d : '')); };
const num = (t, re) => { const m = re.exec(t); return m ? parseFloat(m[1]) : null; };
async function pos(sel) { const t = await L.q(`data get entity ${sel} Pos`, 400); const m = /\[([-\d.]+)d, ([-\d.]+)d, ([-\d.]+)d\]/.exec(t); return m ? m.slice(1).map(parseFloat) : null; }
(async () => {
  const mode = process.argv[2] || 'all';
  // ------------------------------------------------------------ bubble elevators: item up the right shaft, down the left shaft
  if (mode === 'all' || mode === 'bubble') {
    await L.q('kill @e[type=item]', 200);
    for (let i = 0; i < fleet.sites.length; i++) {
      const s = fleet.sites[i]; const tx = s.tx + 8192, tz = s.tz + 8192, land = s.land_y;
      await L.q(`forceload add ${tx - 8} ${tz - 8} ${tx + 8} ${tz + 8}`, 800);
      await L.q(`summon item ${tx + 0.5} 79 ${tz - 1 + 0.5} {Item:{id:"minecraft:cobblestone",count:1},Tags:["up${i}"]}`, 150);
      await L.q(`summon item ${tx + 0.5} ${land - 2} ${tz + 1 + 0.5} {Item:{id:"minecraft:diamond",count:1},Tags:["dn${i}"]}`, 150);
    }
    await L.sleep(75000);
    for (let i = 0; i < fleet.sites.length; i++) {
      const s = fleet.sites[i]; const land = s.land_y;
      const up = await pos(`@e[type=item,tag=up${i},limit=1]`), dn = await pos(`@e[type=item,tag=dn${i},limit=1]`);
      rec(`bubble elevator ${s.name}: item rises in the UP shaft`, !!up && up[1] > land - 3, `y79 -> y${up && up[1].toFixed(1)} (landing y${land})`);
      rec(`bubble elevator ${s.name}: item sinks in the DOWN shaft`, !!dn && dn[1] < 82, `y${land - 2} -> y${dn && dn[1].toFixed(1)}`);
    }
  }
  fs.writeFileSync(L.EX + '/sky_results_' + mode + '.json', JSON.stringify(R, null, 1));
  console.log('SUMMARY', R.filter(r => r.ok).length + '/' + R.length);
  process.exit(0);
})().catch(e => { console.error('ERR', e); process.exit(1); });
