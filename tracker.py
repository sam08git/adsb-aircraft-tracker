import json, sys, math, re
def latest(lines):
    tracks = {}
    for line in lines:
        r = json.loads(line)
        ident = r['icao'].upper()
        lat, lon, t = (float(r[k]) for k in ('lat','lon','timestamp'))
        if not re.fullmatch(r'[0-9A-F]{6}',ident) or not all(map(math.isfinite,(lat,lon,t))) or not (-90 <= lat <= 90 and -180 <= lon <= 180):
            raise ValueError('Invalid observation')
        if ident not in tracks or t >= tracks[ident]['timestamp']:
            tracks[ident] = dict(icao=ident,lat=lat,lon=lon,timestamp=t)
    return tracks

if __name__ == '__main__':
    with open(sys.argv[1]) as f:
        print(json.dumps(latest(f),indent=2))
