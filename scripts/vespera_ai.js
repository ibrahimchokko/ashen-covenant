/* Vespera AI. dt and cooldowns are in seconds. Draw in world coordinates. */
function vesperaUpdate(e, dt, ctx) {
  if (e.hp <= 0 || dt <= 0) return;
  const s = e._vespera ||= { speed: e.speed, phase: null, summoned: false, next: 0 };
  const fraction = e.hp / e.hpMax;
  const phase = fraction > 0.6 ? 'opening' : fraction > 0.25 ? 'chorus' : 'final';
  if (phase !== s.phase) {
    s.phase = phase;
    ctx.toast('Vespera: ' + phase, '#e0283c', 2);
  }
  e.speed = s.speed * (phase === 'final' ? 1.25 : 1);
  if (fraction <= 0.6 && !s.summoned) {
    s.summoned = true;
    for (let i = 0; i < 3; i++) {
      const a = i * Math.PI * 2 / 3;
      ctx.spawnEnemy('risen_skeleton', e.x + 75 * Math.cos(a), e.y + 75 * Math.sin(a), false);
    }
  }
  const p = ctx.player;
  e.flip = p.x < e.x;
  if (e.attack) {
    const a = e.attack;
    a.t += dt;
    if (!a.done && a.t >= a.wind) {
      a.done = true;
      let hit = false;
      const dx = p.x - a.x, dy = p.y - a.y;
      if (a.kind === 'sweep') {
        hit = Math.hypot(dx, dy) <= 110 &&
          Math.abs(ctx.angDiff(Math.atan2(dy, dx), a.angle)) <= 50 * Math.PI / 180;
      } else if (a.kind === 'pulse') {
        const along = dx * Math.cos(a.angle) + dy * Math.sin(a.angle);
        const across = -dx * Math.sin(a.angle) + dy * Math.cos(a.angle);
        hit = along >= 0 && along <= 340 && Math.abs(across) <= 24;
      } else if (a.kind === 'ring') {
        hit = Math.hypot(dx, dy) <= 145;
      }
      const mult = a.kind === 'sweep' ? 1.2 : a.kind === 'ring' ? 1.5 : 1;
      if (hit) ctx.hurtPlayer(e.dmg * mult);
      ctx.fx({ type: 'ring', x: a.x, y: a.y, r: a.kind === 'ring' ? 145 : 110,
        color: '#e0283c', t: 0, life: 0.35 });
    }
    if (a.t >= a.wind + 0.4) e.attack = null;
    return;
  }
  e.atkCd = Math.max(0, (e.atkCd || 0) - dt);
  const d = ctx.dist(e, p);
  const angle = Math.atan2(p.y - e.y, p.x - e.x);
  if (e.atkCd <= 0) {
    const choices = phase === 'opening' ? ['sweep', 'pulse'] :
      phase === 'chorus' ? ['sweep', 'pulse', 'ring'] : ['sweep', 'ring'];
    // Prefer a pulse at range when available. Avoid starting a short sweep far away.
    const eligible = choices.filter(k => k === 'sweep' ? d <= 110 :
      k === 'ring' ? d <= 145 : d <= 340);
    if (eligible.length) {
      const kind = eligible[s.next++ % eligible.length];
      const wind = kind === 'sweep' ? 0.8 : kind === 'pulse' ? 1 : 1.2;
      e.attack = { kind, x: e.x, y: e.y, angle, wind, t: 0, done: false };
      e.atkCd = wind + 0.4 + (kind === 'sweep' ? 2.4 : kind === 'pulse' ? 3.2 : 5);
      return;
    }
  }
  const desired = phase === 'opening' && d > 110 ? Math.min(e.range || 70, 90) : 70;
  if (d > desired) {
    const step = Math.min(e.speed * dt, d - desired);
    e.x += Math.cos(angle) * step;
    e.y += Math.sin(angle) * step;
  }
}

function vesperaTelegraph(e, ctx2d) {
  const a = e.attack;
  if (!a || a.done || e.hp <= 0) return;
  const c = ctx2d;
  c.save();
  c.translate(a.x, a.y);
  c.rotate(a.angle);
  c.beginPath();
  if (a.kind === 'sweep') {
    c.moveTo(0, 0);
    c.arc(0, 0, 110, -50 * Math.PI / 180, 50 * Math.PI / 180);
    c.closePath();
  } else if (a.kind === 'pulse') {
    c.rect(0, -24, 340, 48);
  } else {
    c.arc(0, 0, 145, 0, Math.PI * 2);
  }
  c.fillStyle = 'rgba(224,40,60,' + (0.12 + 0.28 * Math.min(1, a.t / a.wind)) + ')';
  c.strokeStyle = '#ff6878';
  c.lineWidth = 2;
  c.fill();
  c.stroke();
  c.restore();
}
