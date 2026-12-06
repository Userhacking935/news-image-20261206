"""data.py -- the day's news for Sunday 6 December 2026.

Written fresh in this recorded session from live research
(2026-12-06 00:15-00:30 UTC). Rule of the edition (per RULES.txt:
events that happened, or were first reported, on 6 December 2026
in ANY time zone): the main list is the 6 December news cycle as
carried by the morning digests; every story carries its true
day/time label (SAT = Saturday 5 Dec, SUN = today). Items from
4 December or earlier that the digests still carry are listed in
DATE CHECK, not in the main list. See RESEARCH.md for sources.
"""
# (n, headline, body, why, place, region, field, source, status, time, lon, lat, scene, stat, ribbon)
PANELS = [
    (1, "MI6: 600,000+ RUSSIANS KILLED",
     "Britain's spy chief says more than 600,000 Russian troops have died in Ukraine, with 1.6 million casualties in all.",
     "WHY IT MATTERS: The highest Western toll yet -- and Moscow is gaining almost no ground for it.",
     "LONDON", "Europe", "WAR", "AP", "OFFICIAL", "SAT",
     -0.1, 51.5, "war", "600,000+", "DOHA FORUM"),
    (2, "MINE SIEGE ENDS: 8 HOSTAGES DEAD",
     "All seven gunmen are killed after separatists storm Barrick's Reko Diq copper-gold camp in Balochistan and seize dozens.",
     "WHY IT MATTERS: One Australian and two South Africans are among the dead -- a flagship foreign project hit.",
     "REKO DIQ", "South Asia", "TERROR", "AP", "CONFIRMED", "SAT-SUN",
     62.3, 29.0, "mine", "8 DEAD", "BALOCHISTAN"),
    (3, "HADJAR ON POLE FOR F1 FINALE",
     "Isack Hadjar takes his first pole, 1:23.956, for the Abu Dhabi Grand Prix -- the last race of the season, 13:00 UTC today.",
     "WHY IT MATTERS: Antonelli is already champion on 427 points; third place is still open in the finale.",
     "ABU DHABI", "Middle East", "SPORT", "FIA", "SCHEDULED", "SUN 13:00 UTC",
     54.4, 24.5, "f1", "1:23.956", "SEASON FINALE"),
    (4, "SAUDI COALITION HITS BACK AT HOUTHIS",
     "The Saudi-led coalition launches a 'decisive military response' after Houthi attacks; the group threatens Riyadh sites.",
     "WHY IT MATTERS: The Red Sea front is widening again, days after the F-16 loss over the strait.",
     "RIYADH", "Middle East", "WAR", "Reuters", "REPORTED", "SAT",
     46.7, 24.7, "desert", "RIYADH", "THREAT TO RIYADH"),
    (5, "WAS THE F-16 DOWNED BY ITS OWN SIDE?",
     "The US is probing whether friendly fire brought down an F-16 near the Strait of Hormuz on Friday; the pilot is safe.",
     "WHY IT MATTERS: Iran claims its rival's missile did it -- and says it seized the rescue drone boat.",
     "HORMUZ", "Middle East", "WAR", "CNN", "CLAIM", "SAT",
     56.5, 26.6, "jet", "1 PILOT SAFE", "FRIENDLY FIRE?"),
    (6, "DEMOCRATS USE IRAN WAR AS SHUTDOWN LEVERAGE",
     "Democrats press to curb Trump's war in Iran as funding talks near next week's deadline, with a shutdown on the table.",
     "WHY IT MATTERS: The war and the budget are now one fight in Washington.",
     "WASHINGTON", "N. America", "POLITICS", "Reuters", "REPORTED", "SUN",
     -77.0, 38.9, "capitol", "1 WEEK", "FUNDING FIGHT"),
    (7, "CHINA TESTED A SATELLITE MISSILE KILL",
     "Reuters: in late October, China used an orbiting satellite to fire a projectile at a ground-launched missile -- a first.",
     "WHY IT MATTERS: The first known space-based intercept changes what missile defence means.",
     "BEIJING", "East Asia", "DEFENCE", "Reuters", "REPORTED", "SUN",
     116.4, 39.9, "satellite", "1ST KNOWN", "SPACE WEAPON"),
    (8, "TSMC BREAKS GROUND ON 5TH ARIZONA FAB",
     "Trump joins the groundbreaking for TSMC's fifth Arizona plant; total US investment stays at $265 billion.",
     "WHY IT MATTERS: The biggest industrial bet in US history keeps growing -- with Apple, AMD and Qualcomm watching.",
     "ARIZONA", "N. America", "INDUSTRY", "LTN", "OFFICIAL", "FRI",
     -112.1, 33.4, "fab", "$265B", "CHIPS RUSH"),
    (9, "NVIDIA DELAYS ITS 10-Q FILING",
     "Nvidia cites 'material weaknesses' in controls, delays its quarterly filing and reviews Taiwan shipments for legality.",
     "WHY IT MATTERS: Its CEO and a former executive are now subjects of an independent investigation.",
     "SANTA CLARA", "N. America", "MARKETS", "Reuters", "OFFICIAL", "SAT",
     -121.9, 37.4, "chip", "10-Q LATE", "CHIP GIANT"),
    (10, "AI LABS WARN: INTERNET CRYPTO IS WEAK",
     "OpenAI and Anthropic say tests of unreleased models found flaws in the maths behind internet cryptography.",
     "WHY IT MATTERS: Both labs are racing to harden password tech after the NSA's post-quantum call on Dec 2.",
     "SAN FRANCISCO", "N. America", "AI", "The Verge", "OFFICIAL", "SUN",
     -122.4, 37.8, "crypto", "2 LABS", "POST-QUANTUM"),
    (11, "TRUMP THREATENS 300% TARIFFS",
     "Firms that do not build in the US could face 300% tariffs, Trump warns at the Reagan Library.",
     "WHY IT MATTERS: The threat lands as foreign firms already warn of rising risks in China.",
     "SIMI VALLEY", "N. America", "TRADE", "UDN", "OFFICIAL", "FRI",
     -118.8, 34.3, "tariff", "300%", "TRADE WAR"),
    (12, "HOUSE DEMOCRATS HIT 258 SEATS",
     "Democrats secure at least 258 of 435 House seats -- their largest majority since 1992 -- as the last races are called.",
     "WHY IT MATTERS: A blue-wave House takes power in January with a mandate to cut costs.",
     "WASHINGTON", "N. America", "POLITICS", "AP", "REPORTED", "SUN",
     -77.0, 38.9, "seats", "258", "BLUE WAVE"),
    (13, "NEPAL FLOOD SURVIVORS STILL WAIT",
     "A hundred days after August floods killed thousands, survivors seethe as aid lags; the toll is now 5,366.",
     "WHY IT MATTERS: 3,915 missing were declared dead on Dec 3 -- families can finally claim death certificates.",
     "KATHMANDU", "South Asia", "DISASTER", "ABC", "REPORTED", "SUN",
     85.3, 27.7, "flood", "100 DAYS", "AID LAGS"),
]

# (headline, place, source, status, time) -- status badge letter:
# C = confirmed (2+ outlets), O = official, R = one outlet, CL = one side's claim
ALSO = [
    ("FORT HOOD SHOOTER EXECUTED BY FIRING SQUAD", "FORT HOOD", "AP", "C", "SAT"),
    ("GREECE TAX SITE TAKEN OFFLINE BY CYBER-ATTACK", "ATHENS", "BBC", "R", "SAT"),
    ("HEZBOLLAH LAUNCHES POLITICAL MOVEMENT", "BEIRUT", "BBC", "R", "SAT"),
    ("MANGIONE LAWYERS ASK FOR 25-YEAR MAXIMUM", "NEW YORK", "BBC", "R", "SAT"),
    ("US EMBASSY WARNS OF GANG ATTACKS IN GUATEMALA CITY", "GUATEMALA CITY", "ABC", "O", "SUN"),
    ("SAUDI ARABIA ACCUSES HOUTHIS OF PORT ATTACK", "RIYADH", "ABC", "CL", "SUN"),
    ("BITCOIN HITS TWO-YEAR LOW ON AI ENCRYPTION FEARS", "LONDON", "Reports", "R", "SUN"),
    ("KIM RETURNS TO N. KOREA AFTER CHINA TRIP", "PYONGYANG", "Reports", "R", "SUN"),
    ("JOSHUA WONG APPEALS 10-YEAR SENTENCE", "HONG KONG", "Reports", "R", "SUN"),
    ("UN CONCERN AS KOSOVO EXPELS TWO OFFICIALS", "PRISTINA", "ABC", "R", "SAT"),
    ("SENEGAL FAMILIES AWAIT SHIPWRECK SURVIVORS", "DAKAR", "ABC", "R", "SAT"),
    ("COPENHAGEN OPENS WATER CULTURE HOUSE, 10 POOLS", "COPENHAGEN", "ABC", "O", "SUN"),
    ("TAIWAN PREMIER REFUSES COUNTERSIGNATURE, 11TH TIME", "TAIPEI", "LTN", "O", "SUN"),
    ("MAN SHOT BY ICE IN SAN ANTONIO, CRITICAL BUT STABLE", "SAN ANTONIO", "PBS", "R", "SAT"),
    ("COLLEGE FOOTBALL PLAYOFF FIELD REVEALED TODAY", "BRISTOL", "ESPN", "O", "SUN"),
    ("NFL WEEK 14: SUNDAY SLATE KICKS OFF", "NEW YORK", "NFL", "O", "SUN"),
    ("FOREIGN FIRMS' CHINA CONCERNS GROW, US WARNS", "BEIJING", "AP", "R", "SUN"),
    ("UN CHIEF: HORMUZ COULD REOPEN IF US RESPECTS IRAN", "DOHA", "Ming Pao", "O", "SAT"),
    ("MIGRANT BOAT CAPSIZES OFF MAURITANIA COAST", "NOUAKCHOTT", "Reports", "R", "SUN"),
    ("SETTLERS SET FIRE TO CHURCHES IN WEST BANK", "RAMALLAH", "Reports", "R", "SUN"),
    ("RUSSIA POUNDS KYIV WITH MISSILES, 2 KILLED", "KYIV", "ABC", "R", "SAT"),
    ("N. KOREA NUCLEAR SUB IN FINAL BUILD STAGE", "SEOUL", "Reports", "R", "SUN"),
    ("S. KOREA COURT REJECTS AI-CHEATING ARREST", "SEOUL", "Reports", "R", "SUN"),
]

DATECHECK_NOT = [
    ("WOOLWORTHS BREACH", "4 DEC"),
    ("NEPAL: 3,915 DEAD", "3 DEC"),
    ("FUJIAN TUNNEL FIRE", "4 DEC"),
    ("F-16 CRASH", "4 DEC"),
    ("ABBY CHOI VERDICT", "4 DEC"),
    ("KIM-XI TALKS", "2 DEC"),
]

DATECHECK_OPEN = [
    ("F1 RESULT", "NOT YET RUN"),
    ("CFP FIELD", "NOON ET"),
    ("NFL RESULTS", "TONIGHT"),
    ("SHUTDOWN TALKS", "STILL OPEN"),
    ("F-16 CAUSE", "PROBE OPEN"),
    ("HEZBOLLAH PROTESTS", "STILL OPEN"),
]

DATECHECK_NEW = [
    ("MI6 TOLL", "NEW FIGURE"),
    ("NVIDIA 10-Q", "NEW TODAY"),
    ("CRYPTO WARNING", "NEW TODAY"),
]

# Day-parts strip: (phase, event)
DAYPARTS = [
    ("OVERNIGHT", "MI6 TOLL + REKO DIQ TOLL CONFIRMED"),
    ("MORNING", "HOUSE DEMOCRATS REACH 258 SEATS"),
    ("MIDDAY", "ABU DHABI GP LIGHTS OUT 13:00 UTC"),
    ("EVENING", "PLAYOFF FIELD REVEALED, NOON ET"),
    ("TONIGHT", "NFL WEEK 14 + SHUTDOWN TALKS"),
]

STANDFIRST = [
    "MI6 puts Russian war dead past 600,000",
    "Reko Diq siege ends with eight hostages dead",
    "Hadjar on pole for the season finale",
    "House Democrats reach 258 seats",
]

# (big number, label, story number)
NUMBERS = [
    ("600,000+", "RUSSIAN TROOPS KILLED", 1),
    ("1.6M", "RUSSIAN CASUALTIES IN ALL", 1),
    ("8", "HOSTAGES DEAD AT REKO DIQ", 2),
    ("258", "HOUSE SEATS, DEMOCRATS", 12),
    ("1:23.956", "HADJAR POLE, ABU DHABI", 3),
    ("300%", "TARIFF THREAT, TRUMP", 11),
]

REGION_COLORS = {
    "N. America": (43, 72, 139),
    "Europe": (176, 42, 42),
    "Middle East": (212, 144, 20),
    "South Asia": (46, 125, 90),
    "East Asia": (104, 74, 148),
    "Africa": (160, 96, 48),
    "Oceania": (42, 120, 140),
}

PIN_COLORS = {
    "N. America": (43, 72, 139),
    "Europe": (176, 42, 42),
    "Middle East": (212, 144, 20),
    "South Asia": (46, 125, 90),
    "East Asia": (104, 74, 148),
    "Africa": (160, 96, 48),
    "Oceania": (42, 120, 140),
}
