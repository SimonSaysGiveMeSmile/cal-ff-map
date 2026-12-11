import json, sys, collections
src, out = sys.argv[1], sys.argv[2]
g = json.load(open(src))
feats = []
c = collections.Counter()
for f in g['features']:
    p = f['properties']
    ca = p.get('construction_annotation') or {}
    bp = p.get('best_permit_matches') or []
    pops = [float(x['cafo_population']) for x in bp if x.get('cafo_population') not in (None, '')]
    c['permit'] += bool(bp)
    props = {
        'id': p['facility_id'],
        'animal': p['animal_type'],
        'county': p['county'] or '',
        'zip': p['zip_code'] or '',
        'tract': p['census_tract'] or '',
        'bg': p['census_blockgroup'] or '',
        'nb': int(p['n_buildings']),
        'fp': round(float(p['footprint_sq_m'])),
        'cl': p['construction_lower'] or '', 'cu': p['construction_upper'] or '',
        'dl': p['destruction_lower'] or '', 'du': p['destruction_upper'] or '',
        'lagoon': ca.get('has_lagoon'), 'indoor': ca.get('is_primarily_indoors'),
        'popchg': ca.get('significant_population_change'),
        'permits': len(bp),
        'wdid': ';'.join(x['wdid'] for x in bp if x.get('wdid')),
        'prog': ';'.join(sorted({x['regulatory_program'] for x in bp if x.get('regulatory_program')})),
        'pop': round(sum(pops)) if pops else None,
    }
    lon, lat = round(float(p['longitude']), 5), round(float(p['latitude']), 5)
    feats.append({'type': 'Feature', 'geometry': {'type': 'Point', 'coordinates': [lon, lat]}, 'properties': props})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(out, 'w'), separators=(',', ':'))
print(len(feats), c, collections.Counter(type(f['properties']['lagoon']).__name__ for f in feats))
