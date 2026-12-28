// One adapter per state. Every dataset is an official, key-free open-data table.
// toLead() receives all rows of one entity (Oregon publishes one row per associated name).

const day = (v) => (v ? String(v).slice(0, 10) : null);
const clean = (...parts) => parts.map((p) => String(p ?? '').trim()).filter(Boolean).join(' ').replace(/\s+/g, ' ') || null;

function entityKind(raw) {
    const t = String(raw ?? '').toUpperCase();
    if (/NON-?PROFIT|NOT-FOR-PROFIT|NON-STOCK|RELIGIOUS/.test(t)) return 'nonprofit';
    if (/LIMITED LIABILITY COMPANY|^LLC$/.test(t)) return 'llc';
    if (/PARTNERSHIP|^LLP$/.test(t)) return 'partnership';
    if (/CORPORATION|^STOCK$/.test(t)) return 'corporation';
    if (/ASSUMED BUSINESS NAME/.test(t)) return 'dba';
    return 'other';
}

const CO_TYPES = {
    DLLC: 'llc', FLLC: 'llc', DPC: 'corporation', FPC: 'corporation', 'DPC-PBC': 'corporation', DNC: 'nonprofit', FNC: 'nonprofit',
    DLP: 'partnership', FLP: 'partnership', DLLP: 'partnership', FLLP: 'partnership', DLLLP: 'partnership', FLLLP: 'partnership',
};
const TX_TYPES = {
    CL: 'llc', CI: 'llc', CT: 'corporation', CF: 'corporation', CP: 'corporation', CU: 'corporation', CN: 'nonprofit', CM: 'nonprofit',
    PL: 'partnership', PF: 'partnership',
};

export const SOURCES = {
    CO: {
        name: 'Colorado', host: 'data.colorado.gov', dataset: '4ykn-tg5h',
        id: 'entityid', date: 'entityformdate', street: 'principaladdress1',
        where: "entitystatus not in ('Voluntarily Dissolved','Withdrawn','Converted','Effectiveness Prevented')",
        toLead([r]) {
            return {
                name: clean(r.entityname),
                entityType: CO_TYPES[r.entitytype] ?? 'other', entityTypeRaw: r.entitytype ?? null,
                isForeign: /^F/.test(r.entitytype ?? ''), status: r.entitystatus ?? null,
                street: clean(r.principaladdress1), street2: clean(r.principaladdress2), city: clean(r.principalcity),
                region: r.principalstate ?? null, zip: r.principalzipcode ?? null, addressType: 'principal',
                registeredAgent: clean(r.agentorganizationname) ?? clean(r.agentfirstname, r.agentmiddlename, r.agentlastname, r.agentsuffix),
            };
        },
    },
    CT: {
        name: 'Connecticut', host: 'data.ct.gov', dataset: 'n7gp-d28j',
        id: 'accountnumber', date: 'date_registration', street: 'billingstreet',
        where: "status = 'Active'",
        toLead([r]) {
            const naics = /\((\d{6})\)/.exec(r.naics_code ?? '')?.[1] ?? null;
            return {
                name: clean(r.name), entityType: entityKind(r.business_type), entityTypeRaw: r.business_type ?? null,
                isForeign: r.citizenship ? r.citizenship !== 'Domestic' : null, status: r.status ?? null,
                street: clean(r.billingstreet), street2: clean(r.billing_unit), city: clean(r.billingcity),
                region: r.billingstate ?? null, zip: r.billingpostalcode ?? null, addressType: 'principal',
                email: clean(r.business_email_address)?.toLowerCase() ?? null,
                naics, naicsTitle: naics ? r.naics_code.replace(/\s*\(\d{6}\)\s*$/, '') : null,
            };
        },
    },
    NY: {
        name: 'New York', host: 'data.ny.gov', dataset: 'n9v6-gdp6',
        id: 'dos_id', date: 'initial_dos_filing_date', street: 'dos_process_address_1',
        where: "entity_type not like 'RESERVATION%'",
        toLead([r]) {
            return {
                name: clean(r.current_entity_name), entityType: entityKind(r.entity_type), entityTypeRaw: r.entity_type ?? null,
                isForeign: /FOREIGN/.test(r.entity_type ?? ''), status: 'Active',
                street: clean(r.dos_process_address_1), street2: clean(r.dos_process_address_2), city: clean(r.dos_process_city),
                region: r.dos_process_state ?? null, zip: r.dos_process_zip ?? null, addressType: 'service_of_process',
                county: r.county ?? null, registeredAgent: clean(r.registered_agent_name),
            };
        },
    },
    OR: {
        name: 'Oregon', host: 'data.oregon.gov', dataset: 'tckn-sxa6',
        id: 'registry_number', date: 'registry_date', street: 'address',
        where: "entity_type != 'RESERVED NAME'", sharedWhere: "associated_name_type = 'PRINCIPAL PLACE OF BUSINESS'",
        toLead(rows) {
            const by = (t) => rows.find((r) => r.associated_name_type === t);
            const person = (r) => r && (clean(r.entity_of_record_name, r.not_of_record_entity) ?? clean(r.first_name, r.middle_name, r.last_name, r.suffix));
            const [r] = rows;
            const principal = by('PRINCIPAL PLACE OF BUSINESS');
            const a = principal ?? by('MAILING ADDRESS') ?? {};
            return {
                name: clean(r.business_name), entityType: entityKind(r.entity_type), entityTypeRaw: r.entity_type ?? null,
                isForeign: /^FOREIGN/.test(r.entity_type ?? ''), status: 'Active',
                street: clean(a.address), street2: clean(a.address_continued), city: clean(a.city), region: a.state ?? null, zip: a.zip ?? null,
                addressType: principal ? 'principal' : (a.address ? 'mailing' : null),
                registeredAgent: person(by('REGISTERED AGENT')) ?? null, contactName: person(by('AUTHORIZED REPRESENTATIVE')) ?? null,
            };
        },
    },
    TX: {
        name: 'Texas', host: 'data.texas.gov', dataset: '9cir-efmm',
        id: 'taxpayer_number', date: 'sos_charter_date', street: 'taxpayer_address',
        where: "right_to_transact_business_code = 'A'",
        toLead([r]) {
            return {
                name: clean(r.taxpayer_name), entityType: TX_TYPES[r.taxpayer_organizational_type] ?? 'other',
                entityTypeRaw: r.taxpayer_organizational_type ?? null,
                isForeign: null, status: 'Active',
                street: clean(r.taxpayer_address), street2: null, city: clean(r.taxpayer_city), region: r.taxpayer_state ?? null,
                zip: r.taxpayer_zip ?? null, addressType: 'taxpayer_mailing',
            };
        },
    },
};

// New York and Oregon stay off until their terms for commercial reuse are confirmed.
export const STATES = ['CO', 'CT', 'TX'];

const EMPTY = {
    name: null, trade: null, tradeSource: null, naics: null, naicsTitle: null, entityType: null, entityTypeRaw: null, isForeign: null,
    status: null, formedAt: null, street: null, street2: null, city: null, region: null, zip: null, addressType: null,
    email: null, registeredAgent: null,
};

export function normalize(state, rows) {
    const s = SOURCES[state];
    const entityId = String(rows[0][s.id]);
    const sourceUrl = `https://${s.host}/resource/${s.dataset}.json?${s.id}=${encodeURIComponent(entityId)}`;
    return { state, entityId, ...EMPTY, ...s.toLead(rows), formedAt: day(rows[0][s.date]), sourceUrl };
}
