"""Supplier Ledger configuration: brand, categories, evidence patterns, states."""
import re

BRAND = "Supplier Ledger"
TAGLINE = "Verified US manufacturing suppliers, with a source and a date on every fact."
SITE_URL = "https://suppliers.rankcitations.com"
PUBLISHER = "RankCitations"
CONTACT_EMAIL = "hello@rankcitations.com"
CTA_URL = "https://b2bleadsfromai.com/scan"
MIN_LIST = 5            # never publish a list page with fewer suppliers than this
MIN_PROFILE_FIELDS = 6  # verified fields needed for a full profile page
STALE_DAYS = 60

DISCLOSURE = ("Published by RankCitations, a paid SEO and AEO service. Links to B2B Leads from AI go to a partner "
              "service that helps suppliers get named in AI answers. Listings are free. Order is never paid for.")

# slug -> config. `maps_term` is the Google Maps search used to find candidates.
# `evidence` must match text on the company's OWN website before it is listed in the category.
CATEGORIES = {
    "injection-molding": dict(
        name="Injection molding companies", singular="injection molder", short="Injection molding",
        maps_term="plastic injection molding company", alt_terms=["injection molder"],
        evidence=r"\binjection[- ]mold(?:ing|ed|er|ers)\b",
        intro=("Plastic injection molders make parts by injecting molten resin into a steel or aluminum mold. "
               "Buyers usually compare press tonnage, resin experience, in-house tooling, cleanroom capacity and "
               "quality certifications such as ISO 9001, ISO 13485 (medical) and IATF 16949 (automotive).")),
    "cnc-machining": dict(
        name="CNC machining companies", singular="CNC machine shop", short="CNC machining",
        maps_term="CNC machine shop", alt_terms=["precision machining company"],
        evidence=r"\bCNC\b[^.]{0,60}\b(?:machin|mill|turn|lathe|swiss)|\bprecision machin(?:ing|ed)\b|\bmachine shop\b",
        intro=("CNC machine shops cut parts from metal or plastic stock on computer-controlled mills, lathes and "
               "Swiss-type machines. Buyers compare axis count, part size, materials, inspection equipment and "
               "certifications such as AS9100 (aerospace), ISO 13485 (medical) and ITAR registration (defense).")),
    "forging": dict(
        name="Forging companies", singular="forging company", short="Forging",
        maps_term="forging company",
        evidence=r"\b(?:open[- ]die|closed[- ]die|impression[- ]die|seamless rolled ring|hot|cold|drop|press|upset)?\s*forgings?\b|\bforge shop\b",
        intro=("Forging companies shape heated or cold metal under pressure, by open-die, closed-die (impression-die) "
               "or ring rolling. Buyers compare alloys, part weight range, heat treatment and machining in house, and "
               "certifications such as ISO 9001, AS9100 and Nadcap.")),
    "pcb-assembly": dict(
        name="PCB assembly companies", singular="PCB assembler", short="PCB assembly",
        maps_term="PCB assembly", alt_terms=["electronics contract manufacturer"],
        evidence=r"\b(?:PCB|PCBA|printed circuit boards?|circuit card)s?\s*(?:assembly|assemblies)\b|\bSMT\b[^.]{0,30}\bassembl|\bsurface[- ]mount[^.]{0,30}\bassembl|\belectronics? manufacturing services\b|\bEMS provider\b",
        intro=("PCB assembly (PCBA) companies place and solder components onto printed circuit boards using SMT and "
               "through-hole processes. Buyers compare volume range, inspection (AOI, X-ray), box build, and standards "
               "such as IPC-A-610, J-STD-001, ISO 13485 and ITAR registration.")),
    "metal-fabrication": dict(
        name="Metal fabrication companies", singular="metal fabricator", short="Metal fabrication",
        maps_term="metal fabrication shop",
        evidence=r"\b(?:sheet metal|metal|steel|stainless|aluminum|structural steel) fabricat(?:ion|ing|or|ors)\b|\bfabrication and welding\b|\bwelding and fabrication\b",
        intro=("Metal fabricators cut, bend, weld and assemble sheet, plate and structural metal into parts and "
               "assemblies. Buyers compare laser and press brake capacity, welding processes, finishing, and "
               "certifications such as ISO 9001 and AWS welder qualifications.")),
    "rubber-gaskets": dict(
        name="Rubber gasket manufacturers", singular="gasket manufacturer", short="Rubber gaskets",
        maps_term="gasket manufacturer",
        evidence=r"\bgaskets?\b",
        intro=("Gasket manufacturers die-cut, mold, extrude or waterjet seals from rubber, foam, cork and other "
               "materials. Buyers compare materials (EPDM, silicone, neoprene, Viton), cutting methods, tolerances "
               "and certifications.")),
    "casters": dict(
        name="Caster and wheel manufacturers", singular="caster manufacturer", short="Casters",
        maps_term="caster wheel manufacturer",
        evidence=r"\bcasters?\b(?!\s*sugar)",
        intro=("Caster companies make or supply swivel and rigid casters and industrial wheels. Buyers compare load "
               "rating, wheel material, bearing type and whether the company manufactures or distributes.")),
    "industrial-packaging": dict(
        name="Industrial packaging companies", singular="industrial packaging supplier", short="Industrial packaging",
        maps_term="industrial packaging manufacturer",
        evidence=r"\bindustrial packaging\b|\bcorrugated (?:boxes|packaging|containers)\b|\bwooden crates?\b|\bcustom crat(?:es|ing)\b|\bprotective packaging\b|\bcustom packaging\b|\bbulk bags?\b|\bFIBCs?\b|\bsteel drums?\b",
        intro=("Industrial packaging suppliers make corrugated containers, crates, foam inserts, drums, bulk bags and "
               "protective packaging for shipping and storage. Buyers compare in-house design, testing, materials "
               "and run sizes.")),
    "hydraulics": dict(
        name="Hydraulic component manufacturers", singular="hydraulics company", short="Hydraulics",
        maps_term="hydraulic components manufacturer",
        evidence=r"\bhydraulic (?:cylinders?|pumps?|valves?|components|systems|power units?|motors?|manifolds?|hoses?|fittings)\b",
        intro=("Hydraulics companies design, build, repair or distribute cylinders, pumps, valves, power units and "
               "hose assemblies. Buyers compare custom design capacity, repair services and the brands supported.")),
    "powder-coating": dict(
        name="Powder coating companies", singular="powder coater", short="Powder coating",
        maps_term="powder coating service",
        evidence=r"\bpowder[- ]coat(?:ing|ed|er|ers)?\b",
        intro=("Powder coaters apply dry powder electrostatically and cure it with heat. Buyers compare oven and "
               "booth size, pretreatment, blasting, color matching and production versus custom work.")),
    "pallet-racking": dict(
        name="Pallet racking companies", singular="pallet racking supplier", short="Pallet racking",
        maps_term="pallet racking manufacturer",
        evidence=r"\bpallet rack(?:s|ing)?\b",
        intro=("Pallet racking companies manufacture, sell, install and inspect selective, drive-in, push-back and "
               "cantilever racks. Buyers compare new versus used stock, permitting help, installation crews and "
               "rack inspection services.")),
    "contract-manufacturing": dict(
        name="Contract manufacturing companies", singular="contract manufacturer", short="Contract manufacturing",
        maps_term="contract manufacturer",
        evidence=r"\bcontract manufactur(?:ing|er|ers)\b",
        intro=("Contract manufacturers build parts or finished products to a customer's design. Buyers compare "
               "processes in house, assembly and box build, supply chain management and certifications.")),
    "metal-stamping": dict(
        name="Metal stamping companies", singular="metal stamper", short="Metal stamping",
        maps_term="metal stamping company",
        evidence=r"\b(?:metal|precision|progressive[- ]die|deep[- ]draw(?:n)?|short[- ]run|high[- ]volume) stampings?\b|\bstampings\b|\bprogressive dies?\b",
        intro=("Metal stampers press sheet or coil into parts with progressive, transfer, compound or deep-draw dies. "
               "Buyers compare press tonnage, in-house tool and die, materials, secondary operations and "
               "certifications such as IATF 16949 and ISO 9001.")),
}

# Categories that get state pages first (top 10 states each)
STATE_PRIORITY = ["injection-molding", "cnc-machining", "forging", "pcb-assembly"]

STATES = {
    "AL": "Alabama", "AK": "Alaska", "AZ": "Arizona", "AR": "Arkansas", "CA": "California", "CO": "Colorado",
    "CT": "Connecticut", "DE": "Delaware", "FL": "Florida", "GA": "Georgia", "HI": "Hawaii", "ID": "Idaho",
    "IL": "Illinois", "IN": "Indiana", "IA": "Iowa", "KS": "Kansas", "KY": "Kentucky", "LA": "Louisiana",
    "ME": "Maine", "MD": "Maryland", "MA": "Massachusetts", "MI": "Michigan", "MN": "Minnesota",
    "MS": "Mississippi", "MO": "Missouri", "MT": "Montana", "NE": "Nebraska", "NV": "Nevada",
    "NH": "New Hampshire", "NJ": "New Jersey", "NM": "New Mexico", "NY": "New York", "NC": "North Carolina",
    "ND": "North Dakota", "OH": "Ohio", "OK": "Oklahoma", "OR": "Oregon", "PA": "Pennsylvania",
    "RI": "Rhode Island", "SC": "South Carolina", "SD": "South Dakota", "TN": "Tennessee", "TX": "Texas",
    "UT": "Utah", "VT": "Vermont", "VA": "Virginia", "WA": "Washington", "WV": "West Virginia",
    "WI": "Wisconsin", "WY": "Wyoming",
}
STATE_ABBR = {v: k for k, v in STATES.items()}

CERTS = {
    "ISO 9001": r"\bISO[\s:-]*9001\b",
    "ISO 13485": r"\bISO[\s:-]*13485\b",
    "AS9100": r"\bAS[\s-]*9100\b",
    "IATF 16949": r"\b(?:IATF|ISO/TS|TS)[\s-]*16949\b",
    "ISO 14001": r"\bISO[\s:-]*14001\b",
    "ITAR registered": r"\bITAR[\s-]*(?:registered|compliant|registration)\b|\bregistered with (?:the )?(?:U\.?S\.? )?(?:State Department|DDTC)\b",
    "Nadcap": r"\bNadcap\b|\bNADCAP\b",
    "FDA registered": r"\bFDA[\s-]*registered\b",
    "IPC-A-610": r"\bIPC[\s-]*A[\s-]*610\b",
    "J-STD-001": r"\bJ-STD-001\b",
    "AWS welding": r"\bAWS\s*D1\.[1-6]\b|\bAWS[\s-]*certified\b",
    "ISO 45001": r"\bISO[\s:-]*45001\b",
}
CERT_NEGATIVE = re.compile(r"working toward|pursuing|in (?:the )?process of|plan(?:s|ning)? to|seeking", re.I)

INDUSTRIES = {
    "Medical": r"\bmedical\b",
    "Aerospace": r"\baerospace\b",
    "Automotive": r"\bautomotive\b",
    "Defense": r"\bdefen[sc]e\b|\bmilitary\b",
    "Oil and gas": r"\boil (?:and|&) gas\b",
    "Agriculture": r"\bagricultur",
    "Electronics": r"\belectronics\b",
    "Food and beverage": r"\bfood (?:and|&) beverage\b|\bfood processing\b",
    "Energy": r"\b(?:renewable )?energy\b|\bpower generation\b",
    "Consumer products": r"\bconsumer (?:products|goods)\b",
    "Construction": r"\bconstruction\b",
    "Telecommunications": r"\btelecom",
    "Semiconductor": r"\bsemiconductor",
    "Rail and transportation": r"\brail\b|\btransportation\b",
}
INDUSTRY_CONTEXT = re.compile(r"industr|market|serv(?:e|es|ing)|customers|sectors", re.I)

EQUIPMENT = (r"\b\d{2,4}\s*(?:-|to|–)\s*\d{2,4}[\s-]*tons?\b|\b\d{2,4}[\s-]*tons?\b[^.]{0,40}\bpress|"
             r"\b[3-9][\s-]*axis\b|\bSwiss[\s-]*(?:type|style)\b|\bwire EDM\b|\bCMMs?\b|\bpick[\s-]*and[\s-]*place\b|"
             r"\bSMT lines?\b|\bpress brakes?\b|\bfiber laser|\blaser cutt|\brobotic weld|\bAOI\b|\bX-ray inspection\b|"
             r"\bcleanroom\b|\bclean room\b|\bISO (?:Class )?[5-8] clean")

FOUNDED = r"\b(?:since|founded in|established in|established|est\.|founded)\s*(1[89]\d\d|20[0-2]\d)\b"

# Domains that are never a company's own website
BLOCKED_DOMAINS = ("facebook.com", "linkedin.com", "yelp.com", "thomasnet.com", "google.com", "business.site",
                   "instagram.com", "yellowpages.com", "bbb.org", "mapquest.com", "manta.com", "iqsdirectory.com",
                   "ensun.io", "revenuebase.ai", "angi.com", "homeadvisor.com", "houzz.com", "wix.com",
                   "godaddysites.com", "sites.google.com", "x.com", "twitter.com", "youtube.com")

# Sub-pages (certification or industry) worth publishing per category, matched to how buyers ask.
ALLOWED_SUBS = {
    "injection-molding": ["iso-13485", "medical", "iatf-16949", "automotive", "iso-9001"],
    "cnc-machining": ["as9100", "itar-registered", "iso-13485", "medical", "aerospace", "nadcap", "iso-9001"],
    "forging": ["as9100", "aerospace", "iso-9001"],
    "pcb-assembly": ["ipc-a-610", "itar-registered", "iso-13485", "as9100", "iso-9001"],
    "metal-fabrication": ["iso-9001", "itar-registered"],
    "rubber-gaskets": ["iso-9001"],
    "industrial-packaging": ["iso-9001"],
    "contract-manufacturing": ["iso-13485", "itar-registered", "medical", "iso-9001"],
    "metal-stamping": ["iatf-16949", "automotive", "iso-9001"],
}
MIN_SUB = 8
# state x sub pages only for these buyer questions
STATE_SUBS = {("injection-molding", "medical"), ("injection-molding", "iso-13485"), ("cnc-machining", "as9100"),
              ("cnc-machining", "itar-registered"), ("pcb-assembly", "itar-registered"), ("pcb-assembly", "iso-13485")}
MIN_STATE_SUB = 8
# Exclude a company from a category when its home title/description or Google category matches these
NEGATIVE = {
    "forging": r"blacksmith|knife|knives|class(?:es)?\b|workshop|gift|wedding|experience|axe|jewel|sword",
    "casters": r"broadcast|podcast",
    "powder-coating": r"auto body|collision",
    "injection-molding": r"machinery (?:sales|repair|dealer)|machine repair|used machinery|robot(?:s|ics) (?:sales|dealer)",
}
NONPRIORITY_STATE_MIN = 10
NONPRIORITY_STATE_MAX = 5
