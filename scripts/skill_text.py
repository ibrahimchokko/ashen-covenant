"""Act I skill copy, generated from combat parameters."""
def describe(sk):
    p = sk['params']
    m = sk['mechanic']
    if m == 'orbit' and sk['owner'] in ('necromancer','summoner'):
        return f"Summon {p['count']} allies for {2.5*p['duration']:g}s. The oldest retire when you exceed five."
    if m == 'frenzy':
        return f"For {p['duration']:g}s attack {round(100*p['aspdMult']-100)}% faster, move at {round(100*p['moveMult'])}% speed and recover {p['leechPct']}% of damage as life."
    forms = {
        'volley': 'Fire {count} shots across a {spreadDeg}° fan up to {range} units away.',
        'rain': 'Mark a {radius}-radius area. After {delay}s, strike it {ticks} times over {duration}s.',
        'dash_strike': 'Rush {distance} units through foes in a {width}-wide path.' + (' Hit enemies within {endRadius} of the landing.' if p.get('endRadius') else ''),
        'whirlwind': 'Spin for {duration}s, striking within {radius} units every {tickRate}s.',
        'nova': 'Blast nearby enemies back in a {radius}-radius circle around you.',
        'leap_slam': 'Leap up to {maxDistance} units and slam a {radius}-radius circle on landing.',
        'blink_strike': 'Blink to an enemy and strike {hits} times. Aim within {range} units.',
        'chain': 'Arc through up to {jumps} targets, seeking the next within {range} units. Each jump retains {retain}% damage.',
        'orbit': 'Surround yourself with {count} orbiting blades for {duration}s. Contact hits each enemy once per {hitInterval}s.',
        'piercing_shot': 'After {delay}s, pierce every enemy in a lane {length} long and {width} wide.'
    }
    return forms[m].format(**p,retain=round(p.get('falloff',1)*100)) + f" {round(100*p['dmgMult'])}% damage per hit."

def annotate(skills, elements):
    entries = {s['id']:s for s in skills}
    for s in skills:
        if s['kind'] == 'merge':
            a,b = [entries[k] for k in s['parts']]
            s['cost'] = a['cost'] + b['cost']
            s['cooldown'] = round(max(a['cooldown'],b['cooldown'])*1.2,3)
            body = f"{a['name']} — {describe(a)} After 0.35s, {b['name']} follows at 55% damage. {describe(b)}"
        else:
            body = describe(s)
        s['description'] = body if s['mechanic']=='frenzy' and s['kind']!='merge' else body+' '+elements[s['element']]['statusText']+'.'
