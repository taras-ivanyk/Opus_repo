const ABBR = {
    STREET: 'ST', AVENUE: 'AVE', ROAD: 'RD', DRIVE: 'DR', LANE: 'LN', BOULEVARD: 'BLVD', COURT: 'CT', PLACE: 'PL',
    PARKWAY: 'PKWY', HIGHWAY: 'HWY', TERRACE: 'TER', CIRCLE: 'CIR', EXPRESSWAY: 'EXPY', FREEWAY: 'FWY', TURNPIKE: 'TPKE',
    NORTH: 'N', SOUTH: 'S', EAST: 'E', WEST: 'W', NORTHEAST: 'NE', NORTHWEST: 'NW', SOUTHEAST: 'SE', SOUTHWEST: 'SW',
};

/** Building-level key: "1500 N. Grant Street, Ste R" and "1500 N GRANT ST" become the same string. */
export function buildingKey(street) {
    if (!street) return null;
    const words = String(street).toUpperCase().replace(/[.']/g, '').replace(/[,;]/g, ' ').split(/\s+/).filter(Boolean);
    const out = [];
    for (const w of words) {
        if (out.length > 1 && (/^(STE|SUITE|APT|APARTMENT|UNIT|FL|FLOOR|RM|ROOM|BLDG|PMB)$/.test(w) || w.startsWith('#'))) break;
        out.push(ABBR[w] ?? w);
    }
    // "447 BROADWAY 2ND FL" leaves a dangling ordinal once the floor is cut.
    if (out.length > 2 && out.length < words.length && /^\d+(ST|ND|RD|TH)$/.test(out.at(-1))) out.pop();
    return out.join(' ') || null;
}
