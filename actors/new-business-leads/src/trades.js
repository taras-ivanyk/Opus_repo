// Industry detection. Connecticut publishes a NAICS code, the other states do not,
// so for them the trade is inferred from the company name (tradeSource: "name").

const NAICS = [
    ['landscaping', /^56173/],
    ['cleaning', /^(56172|56174|56179|562)/],
    ['construction', /^23/],
    ['auto_services', /^(8111|441|48841)/],
    ['trucking_logistics', /^(484|488|49[123])/],
    ['food_service', /^(722|3118)/],
    ['beauty', /^8121/],
    ['fitness', /^(71394|61162)/],
    ['health', /^62[123]/],
    ['care_services', /^624/],
    ['real_estate', /^531/],
    ['holding_company', /^551/],
    ['finance_insurance', /^52/],
    ['it_software', /^(5415|5132|518)/],
    ['marketing_design', /^(5418|5414|541613)/],
    ['legal_accounting', /^541[12]/],
    ['consulting', /^5416/],
    ['education', /^611/],
    ['entertainment_media', /^(512|711|516|5131)/],
    ['nonprofit_religious', /^813/],
    ['retail', /^4[45]/],
];

const STREET = '(?:st|street|ave|avenue|rd|road|dr|drive|ln|lane|blvd|boulevard|ct|court|pl|place|way|ter|terrace|cir|circle|pkwy|hwy)';

// Order matters: the first match wins, so specific trades come before generic words.
const NAME = [
    ['nonprofit_religious', /\b(church|ministr(?:y|ies)|iglesia|foundation|scholarship|temple|mosque|charit(?:y|ies|able))\b/],
    ['auto_services', /\b(auto|autos|automotive|auto ?body|car ?wash|detailing|tires?|towing|collision|mechanics?|motors|motorsports?|diesel)\b/],
    ['landscaping', /\b(landscap\w*|lawn|lawncare|tree (?:service|care|removal)s?|irrigation|hardscap\w*|snow (?:removal|plow\w*)|gardening)\b/],
    ['construction', /\b(construction|constructors?|contract(?:ing|ors?)|builders?|remodel\w*|renovations?|roof(?:ing|ers?)|plumb(?:ing|ers?)|electric(?:al)?|electricians?|hvac|heating|carpentry|masonry|concrete|drywall|floor(?:ing|s)|tile|painting|painters?|handyman|home improvements?|excavat\w*|paving|siding|gutters?|fenc(?:e|es|ing)|welding|woodwork\w*|cabinet\w*|insulation)\b/],
    ['cleaning', /\b(clean(?:ing|ers?|outs?)?|janitorial|maids?|junk|hauling|dumpsters?|pressure wash\w*|power wash\w*|housekeeping|septic)\b/],
    ['trucking_logistics', /\b(trucking|truck lines?|freight|logistics?|transport(?:ation|e|s)?|couriers?|hauler?s|cargo|movers|moving|dispatch\w*|deliver(?:y|ies))\b/],
    ['food_service', /\b(restaurants?|pizz(?:a|eria)|grill|kitchen|cafe|coffee|espresso|bakery|bakehouse|bakes|catering|taqueria|tacos?|sushi|ramen|bbq|barbecue|deli|donuts?|diner|bistro|food truck|burgers?|cuisine|eatery|ice cream|tavern|brewing|brewery|boba)\b/],
    ['beauty', /\b(nails?|salon|hair|barbers?|barbershop|beauty|lash(?:es)?|brows?|spa|esthetics?|aesthetics?|tattoos?|skin ?care|makeup)\b/],
    ['fitness', /\b(fitness|gym|yoga|pilates|martial arts|jiu.?jitsu|crossfit|personal training)\b/],
    ['care_services', /\b(day ?care|child ?care|home ?care|preschool|senior care|adult day|companion care|assisted living)\b/],
    ['health', /\b(medical|dental|dentistry|orthodont\w*|clinic|physicians?|therap(?:y|ies|ist|ists|eutics?)|psychotherapy|psychiatr\w*|psycholog\w*|counseling|chiropractic|nursing|acupuncture|md|dds|lcsw|lmft|health|healthcare|behavioral|wellness|optometry|podiatry)\b/],
    ['finance_insurance', /\b(insurance|mortgages?|lending|loans?|wealth|financial|funding|underwriters?|credit|bookkeeping loans)\b/],
    ['legal_accounting', /\b(law|legal|attorneys?|accounting|accountants?|bookkeeping|cpas?|tax(?:es)?|notary|paralegal)\b/],
    ['education', /\b(academy|tutor(?:ing|s)?|school|education(?:al)?|learning|montessori)\b/],
    ['marketing_design', /\b(marketing|advertising|branding|graphics?|seo|social media|interiors?|interior design)\b/],
    ['it_software', /\b(software|tech|technolog(?:y|ies)|it services|cyber\w*|apps?|saas|cloud|data|ai|computers?|labs)\b/],
    ['entertainment_media', /\b(entertainment|productions?|films?|music|records|photography|photo|podcast|pictures|theat(?:er|re)|media|publishing)\b/],
    ['retail', /\b(boutique|apparel|clothing|jewelry|liquors?|grocery|convenience|mini ?mart|vape|smoke shop|florist|floral|flowers|furniture|collectibles|vending|pharmacy|gifts?)\b/],
    ['real_estate', new RegExp(`^\\d+[a-z]?(?:-\\d+)? .*\\b${STREET}\\b|\\b(real ?estate|realty|realtors?|propert(?:y|ies)|rentals?|apartments|homes|land(?: co)?|housing|leasing|estates)\\b`)],
    ['consulting', /\b(consult(?:ing|ants?|ancy)|advisory|advisors?)\b/],
    ['holding_company', /\b(holdings?|holdco|investments?|capital|equity|ventures?)\b/],
];

export const TRADES = [...new Set(NAICS.map(([t]) => t))];

// Trades where the name guess was right at least 74% of the time on 17,100 Connecticut
// companies (March-May 2026) that also have an official code. See scripts/eval-trades.js.
export const HIGH_CONFIDENCE = new Set([
    'construction', 'legal_accounting', 'landscaping', 'retail', 'food_service', 'cleaning', 'beauty', 'real_estate',
    'trucking_logistics', 'finance_insurance', 'auto_services',
]);

export function tradeFromNaics(code) {
    if (!code) return null;
    return NAICS.find(([, re]) => re.test(code))?.[0] ?? 'other';
}

export function tradeFromName(name) {
    const n = String(name ?? '').toLowerCase().replace(/&/g, ' and ').replace(/[^\p{L}\p{N}\- ]+/gu, ' ').replace(/\s+/g, ' ').trim();
    return NAME.find(([, re]) => re.test(n))?.[0] ?? null;
}
