"""SL-009: Top 10 injection molding suppliers in Mexico (Supplier Ledger), checked 27 Dec 2026.

Writes injection-molding-suppliers-mexico/{page.json,candidates.csv,evidence.csv}. Every capability quote below was
read on the supplier's own page on 27 Dec 2026 (Exa page fetch). Scores follow
88v-brain projects/b2b-leads/marketing/content/supplier-list-method.md. No supplier was contacted.
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SLUG = "injection-molding-suppliers-mexico"
D = "2026-12-27"
OUT = ROOT / SLUG

# name, domain, city, source url, fit, features[(claim, quote)], specs[(claim, quote)], extra evidence rows,
# scale, work, standards, lack, request, scores(process, capacity, proof)
WF = "https://westfalltechnik.com/tijuana-mex/"
PM = "https://phillipsmedisize.com/location/queretaro-mexico/"
TI = "https://www.timsmexico.com/injection-molding/"
TW = "https://www.timsmexico.com/who-we-are/"
VI = "https://viantmedical.com/company/locations/mexico/"
EP = "https://www.epcmfg.com/reynosa.html"
PD = "https://www.makeitplastic.com/plastic-injection-molding-in-juarez-mexico/"
BE = "https://www.bemisdemexico.com/nosotros.html"
EV = "https://www.evcoplastics.com/global-locations/mexico/m1-monterrey-mexico"
MU = "https://www.mutsutech.com.mx/aboutus.php"
LI = "https://lianttechnologies.com/"

S = [
 dict(name="Viant Mexico", domain="viantmedical.com", city="Tijuana", url=VI,
      fit="finished medical devices molded and assembled in one plant",
      features=[("scientific injection molding", "Capabilities include scientific injection molding, multi-shot molding, multi-lumen extrusion, and on-site mold-making"),
                ("multi-shot molding", "Scientific injection molding using eDart systems supports precision molding, multi-shot molding, and overmolding across vertical and horizontal presses")],
      specs=[("on-site mold-making", "Capabilities include scientific injection molding, multi-shot molding, multi-lumen extrusion, and on-site mold-making"),
             ("ZEISS CMMs", "Comprehensive metrology infrastructure includes ZEISS CMMs, OGP SmartScope, Micro-Vu systems, optical comparators"),
             ("automated leak testing", "heat staking, siliconization, form-fill-seal, pad printing, laser cutting, and automated leak testing")],
      scale="24/7 molding operations", work="Interventional, diagnostics and drug delivery devices",
      work_quote="finished medical devices across interventional, surgical technologies, diagnostics, and drug delivery applications",
      scale_quote="Known for: 24/7 molding operations, scientific injection molding, automation-heavy production",
      standards=["ISO 13485"], std_quote="Certifications: ISO 13485:2016 Certified; FDA Registered; IMMEX / Maquila compliant",
      lack="a press count, tonnage range or floor area for the Tijuana site",
      request="Ask which presses run in the Class 8 cleanroom and their tonnage. Ask for the IQ, OQ and PQ plan for your mold before it ships.",
      scores=(19, 9, 13),
      images=[dict(file="sl9-viant-tijuana-plant.jpg", width=1200, height=800, kind="source",
                   caption="Viant's medical molding and device assembly plant in Tijuana")]),
 dict(name="Phillips Medisize", domain="phillipsmedisize.com", city="Querétaro", url=PM,
      fit="two- and three-shot parts for medical and automotive",
      features=[("2K/3K injection", "2K/3K Injection"),
                ("in-mold labeling and decoration (IML/IMD)", "Precision Injection Molding Including IML/IMD")],
      specs=[("tooling manufacturing", "Tooling Manufacturing"),
             ("flow and leak testing", "Flow and Leak Testing"),
             ("needle insertion, gluing and UV curing", "Needle Insertion, Gluing and UV Curing")],
      scale="464,057 sq ft, 600 m² Class 8 cleanroom", work="Infusion sets, sunroof components, key fobs",
      work_quote="Infusion Sets", scale_quote="464,057 ft2 (43,110 m2)",
      standards=["ISO 13485", "IATF 16949", "ISO 14001"], std_quote="ISO 13485 ISO 14001 IATF 16949 UL Clean Industry (PROFEPA)",
      lack="a press count or tonnage range",
      request="Ask how many presses fit your part's clamp force and whether the 2K/3K cells are in the cleanroom. Ask for the FDA registration number for the site.",
      scores=(16, 13, 11)),
 dict(name="TIMS Mexico", domain="timsmexico.com", city="Juárez and Tijuana", url=TI,
      fit="large cosmetic parts and automotive light guides",
      features=[("presses from 50T to 2,400T", "60+ presses from 50T to 2,400T across Juárez and Tijuana"),
                ("nitrogen gas-assist molding", "Gas Assist Nitrogen gas-assist molding")],
      specs=[("Rapid Heat Cycle Molding (RHCM)", "RHCM (Rapid Heat Cycle Molding) — high-gloss, weld-line-free surfaces without painting"),
             ("light guides up to 2 meters", "Automotive light guides up to 2 meters"),
             ("parts up to 10 kg", "Max Part Weight Up to 10 kg"),
             ("insert molding", "Insert molding (metal or other substrates)")],
      scale="60+ presses, 160,000 sq ft over two plants", work="Automotive, home appliances, electronics",
      work_quote="serving demanding industrial programs in automotive, home appliances, electronics, and industrial sectors",
      scale_quote="With over 60 injection molding machines ranging from 50T to 2,400T, and in-house tooling capability",
      scale_url=TW, work_url=TW,
      standards=["IATF 16949", "ISO 9001"], std_quote="under IATF 16949 and ISO 9001 certified quality systems", std_url=TW,
      lack="a cleanroom or a medical quality certificate",
      request="Name the plant that will run your tool. Ask which press over 2,000T is free and whether RHCM fits your resin.",
      scores=(18, 12, 9)),
 dict(name="Westfall Technik", domain="westfalltechnik.com", city="Tijuana", url=WF,
      fit="medical parts molded in a Class 8 cleanroom",
      features=[("36 presses from 30 to 1,000 tons", "36presses 30 Tons –1000Tons(6 of the presses in clean room range from 30T –400T)"),
                ("insert molding", "Ultrasonic welding; Hot Stamping, Heat Stake, Medical Kit Assembly, Pad Printing,insert molding")],
      specs=[("on-site tool room", "On-site Tool Room + Staff available for repairsand PM’s"),
             ("molds from 1 to 64 cavities", "1-64 cavities"),
             ("CMM and Smart Scope inspection", "CMM and Smart Scope, validations on-site")],
      scale="75,000 sq ft, 5,700 sq ft Class 8 cleanroom", work="Medical kit assembly",
      work_quote="Ultrasonic welding; Hot Stamping, Heat Stake, Medical Kit Assembly",
      scale_quote="75,000 Sq.Ft. Manufacturing Site (Including Clean room & Secondary)",
      standards=["ISO 13485"], std_quote="ISO 13485: 2016 Registrar Intertek",
      lack="named customer work, part sizes or tolerances",
      request="Ask which of the six cleanroom presses fits your tool. Ask for an RJG process sheet from a similar part.",
      scores=(18, 12, 8)),
 dict(name="Engineered Plastic Components (EPC)", domain="epcmfg.com", city="Reynosa", url=EP,
      fit="appliance parts that need two-shot molding and welding",
      features=[("two-shot molding", "Two-shot molding - Gas Assist - Insert Molding - In-mold Decorations"),
                ("gas assist", "Two-shot molding - Gas Assist - Insert Molding - In-mold Decorations")],
      specs=[("in-mold decoration", "Two-shot molding - Gas Assist - Insert Molding - In-mold Decorations"),
             ("hot plate, spin, sonic and vibration welding", "Hot Plate Welding - Spin Welding - Sonic Welding - Vibration Welding"),
             ("24 presses from 50 to 850 tons", "24 Presses 50-850 Ton")],
      scale="100,000 sq ft, 24/7 operation", work="Appliance industry",
      work_quote="This plant serves mainly the appliance industry", scale_quote="100,000 sq ft",
      standards=["IATF 16949"], std_quote="IATF 16949 Certified",
      lack="a cleanroom, a tolerance figure or medical work",
      request="Ask for a two-shot sample from the Reynosa presses and the weld test method for your joint.",
      scores=(15, 11, 6),
      images=[dict(file="sl9-epc-reynosa-plant.jpg", width=1024, height=576, kind="source",
                   caption="EPC's Reynosa plant, which serves mainly the appliance industry")]),
 dict(name="Bemis de México", domain="bemisdemexico.com", city="Ciénega de Flores, Nuevo León", url=BE,
      fit="very large parts up to 3,600-ton presses",
      features=[("presses from 165 to 3,600 tons", "Cuya capacidad se ubica entre 165 y 3,600 toneladas"),
                ("Class 8 cleanroom", "CLASS 8 CLEAN ROOM AVAILABILITY")],
      specs=[("30 molding machines", "ACTUALMENTE LA PLANTA CUENTA CON 30 MÁQUINAS"),
             ("medical products division", "Asientos Sanitarios, Productos Médicos y Contract Group")],
      scale="More than 34,000 m², opened 1999", work="Toilet seats, medical products, contract molding",
      work_quote="donde se manufacturan productos para las divisiones de Asientos Sanitarios, Productos Médicos y Contract Group",
      scale_quote="ofrece hoy más de 34,000 m2",
      standards=["ISO 9001", "ISO 13485"], std_quote="ISO 9001:2015 ISO 13485:2016",
      lack="a tolerance figure, a tool room or secondary operations on the plant page",
      request="Ask how much contract capacity is left beside the seat and medical divisions, and which press size your part needs.",
      scores=(12, 12, 7)),
 dict(name="Liant Technologies", domain="lianttechnologies.com", city="Ramos Arizpe, Coahuila", url=LI,
      fit="small automotive overmolded parts with copper inserts",
      features=[("overmolding of copper busbars", "Nuestro foco está en overmolding de busbars de cobre"),
                ("2K and 3K molding", "Doble y triple inyección multimaterial para todo tipo de componentes")],
      specs=[("10-ton micro injection press", "Máquina de 10 toneladas de fuerza de cierre dedicada exclusivamente a componentes de alta complejidad técnica"),
             ("9 Arburg machines, 100 to 300 t", "9 Máquinas Arburg"),
             ("end-of-line functional test", "Soldadura ultrasónica, decorado, marcado láser, test funcional EOL")],
      scale="9 Arburg presses, 12 industrial robots", work="Shifters, HMI panels, EV power components",
      work_quote="Shifters, paneles HMI, iluminación interior, botones, trim",
      scale_quote="12 robots industriales 3 cobots 11 celdas auto",
      standards=["IATF 16949", "ISO 9001", "ISO 14001"], std_quote="IATF 16949 ISO 9001 ISO 14001",
      lack="presses above 300 tons and any non-automotive references beyond a general offer",
      request="Ask for a dielectric test record from a busbar overmold and the cycle time on the 10-ton micro press.",
      scores=(16, 4, 9)),
 dict(name="EVCO Plastics de Mexico", domain="evcoplastics.com", city="Guadalupe, Nuevo León (Monterrey)", url=EV,
      fit="large parts up to 2,500 tons near Monterrey",
      features=[("presses up to 2,500 tons", "Up to 2,500 tons"),
                ("gas assist molding", "Gas assist molding")],
      specs=[("insert molding", "Insert molding"),
             ("robotics and automation", "Robotics and automation")],
      scale="71,000 sq ft, 21 molding machines", work="Large part molding, contract manufacturing",
      work_quote="Large part molding", scale_quote="71,000 square feet",
      standards=["ISO 9001", "TS 16949"], std_quote="Certified to ISO9001/TS 16949",
      lack="named customer work or a cleanroom; the plant page cites TS 16949, a standard replaced by IATF 16949 in 2016",
      requests=None,
      request="Ask for the current IATF 16949 certificate, since the page still cites TS 16949, and which press runs your part.",
      scores=(12, 9, 4)),
 dict(name="PDM Plastics", domain="makeitplastic.com", city="Juárez", url=PD,
      fit="two-shot parts and mold transfers into Juárez",
      features=[("two 550-ton two-shot machines", "Two 550-ton two-shot machines"),
                ("insert molding and overmolding", "Insert molding and overmolding")],
      specs=[("13 presses from 45 to 1,400 tons", "13 injection molding machines"),
             ("tool maintenance and repair coordination", "Tool maintenance and repair coordination")],
      scale="13 presses in Juárez", work="Housings, covers and structural parts",
      work_quote="Representative applications may include housings and covers, structural and mechanical components",
      scale_quote="13 injection molding machines",
      standards=["ISO 9001", "IATF 16949"], std_quote="our Juárez facility is also IATF 16949 certified",
      lack="an in-house tool room in Juárez; the page lists tool repair coordination",
      request="Ask who repairs your mold in Juárez and how long a repair takes. Ask for a transfer plan if you are moving an existing tool.",
      scores=(13, 6, 5),
      images=[dict(file="sl9-pdm-juarez-press-floor.jpg", width=1093, height=820, kind="in-use",
                   caption="Molding presses run along the Juárez floor beside packed finished parts"),
              dict(file="sl9-pdm-molding-station.jpg", width=1448, height=1086, kind="in-use",
                   caption="An operator works at a press station beside stacks of clear blue molded parts")]),
 dict(name="Mutsutech", domain="mutsutech.com.mx", city="Tijuana and Monterrey", url=MU,
      fit="decorated parts from two border plants",
      features=[("61 machines in Tijuana, 30 to 850 tons", "now we operate with 61 machines (30 to 850 Tons.)"),
                ("decoration of molded parts", "specializing in custom injection molding and the decoration of plastic molded parts")],
      specs=[("57 machines in Monterrey, 30 to 450 tons", "But we now operate 57 (30 to 450 Tons.) injection machines"),
             ("molding in Tijuana since 1988", "Operation Started in September 1988 with 13 injection molding machines")],
      scale="118 machines over two plants", work="Custom molding since 1988",
      work_quote="We were founded in 1988 specializing in custom injection molding",
      scale_quote="now we operate with 61 machines (30 to 850 Tons.)",
      standards=[], std_quote="",
      lack="certifications, named industries and secondary operations beyond decoration",
      request="Ask which quality certificates cover each plant and which decoration methods they run in-house.",
      scores=(10, 12, 1)),
]

DROPS = [
 ("KS Plastics", "ksplastic.com", "https://www.ksplastic.com/facilities/injection-molding-mexico/", 8, 4, 3, "Tijuana plant page names industries but too few press or process facts"),
 ("TPM", "tpmmfg.com", "https://tpmmfg.com/tpm-juarez-large-tonnage-injection-molding-built-for-scale-complexity-and-partnership/", 8, 4, 3, "Juárez page gives 1,400-ton+ capability; other plant facts are spread across a 2024 overview"),
 ("Techniplas", "techniplas.com", "https://www.techniplas.com/locations/monterrey/", 7, 8, 4, "Monterrey page cites ISO/TS 16949:2009, an outdated certificate"),
 ("Tutamen", "tutamen.com", "https://tutamen.com/facilities/tijuana/", 6, 8, 3, "Plastic injection is one of four plants; press list not found"),
 ("DuPont Spectrum Reynosa", "spectrumplastics.com", "https://www.spectrumplastics.com/about/company/locations/reynosa-mexico/", 7, 6, 4, "10 molding lines; assembly-led medical site"),
 ("ANA Global", "ana-global.com", "https://ana-global.com/about-ana-global/", 8, 8, 3, "120+ machines across five Mexico plants, not broken out by plant"),
 ("Atto", "atto.mx", "https://atto.mx/en/", 6, 2, 2, "Monterrey molder up to 400 tons; few dated plant facts"),
 ("KB Components Mexico", "kbcomponents.com", "https://www.kbcomponents.com/locations/mexico/", 5, 6, 4, "Puebla and Irapuato; press tonnage not published"),
 ("Brecher Manufacturing", "brechermfg.com", "https://brechermfg.com/injection-molding-in-tijuana-mexico/", 3, 1, 2, "Sourcing office with partners; own presses not shown"),
 ("Molded Devices", "moldeddevices.com", "https://www.moldeddevices.com/our-facilities/mexico/", 5, 3, 3, "Contract manufacturing facility; molding detail thin"),
 ("Groupe JBT", "groupejbt.com", "https://en.groupejbt.com/_files/ugd/c8d485_b0e98d770f594f0d998b42c9c5136322.pdf", 4, 2, 3, "Group brochure; Mexico plant not described on its own"),
 ("Formula Plastics", "formulaplastics.com", "https://formulaplastics.com/wp-content/uploads/2021/06/CapabilitiesBrochureFINAL.pdf", 7, 6, 3, "Tecate source is a 2021 brochure, too old to rank"),
 ("Cadrex", "cadrex.com", "https://www.cadrex.com/plastic-injection-molding", 5, 2, 2, "Molding page does not tie capabilities to a Mexico plant"),
 ("Flambeau", "flambeau.com", "https://www.flambeau.com/facility-locations/saltillo-mexico/", 7, 6, 2, "Saltillo has 12 injection presses beside 20 blow-molding presses"),
 ("Clayens Saltillo", "clayens.com", "https://www.clayens.com/implantations/clayens-saltillo", 6, 1, 3, "Thermoset specialist; plant size not published"),
 ("IMP México", "impmex.com", "https://impmex.com/", 6, 4, 1, "Three Juárez plants; press list not published"),
 ("Accudyn", "accudyn.com", "https://www.accudyn.com/accurate/", 4, 1, 2, "Chihuahua plant named without press or process detail"),
 ("AdvancTEK", "advanctek.com", "https://www.advanctek.com/plastic-manufacturing-company-in-saltillo-mexico/", 6, 3, 3, "Saltillo campus is trim and thermoforming-led"),
 ("IMSSA", "grupoimssa.com", "https://grupoimssa.com/ES/services/plastic-injection.html", 7, 4, 1, "Juárez press list to 1,250 tons; few named jobs"),
 ("Plásticos e Inyectores de Saltillo", "plasticoseinyectores.com", "https://www.plasticoseinyectores.com/", 5, 3, 2, "21 presses to 350 tons; blow molding alongside"),
 ("Wattera", "wattera.com", "https://wattera.com/", 9, 5, 1, "30 machines and finishing in Juárez; no named work"),
]


def main():
    OUT.mkdir(exist_ok=True)
    ev, cand, sup = [], [], []
    for s in S:
        n, u = s["name"], s["url"]
        ev.append([n, "identity", n, u, D, n])
        ev.append([n, "location", s["city"], u, D, s["city"]])
        for c, q in s["features"] + s["specs"]:
            ev.append([n, "process", c, u, D, q])
        ev.append([n, "scale or history", s["scale"], s.get("scale_url", u), D, s["scale_quote"]])
        ev.append([n, "work reference", s["work"], s.get("work_url", u), D, s["work_quote"]])
        for st in s["standards"]:
            ev.append([n, "standard mentioned", st, s.get("std_url", u), D, s["std_quote"]])
        ev.append([n, "price review", "No comparable job price located on reviewed pages", u, D, "Review scope: " + u])
        images = []
        for im in s.get("images", []):
            ev.append([n, "illustration", im["caption"], u, D, "Photo on the supplier's own plant page"])
            images.append(dict(im, source=u))
        p, c, w = s["scores"]
        raw = p + c + w
        cand.append([n, s["domain"], u, D, 0, p, c, w, "not tested", 0, 0, raw, round(raw * 100 / 85, 1), "keep", s["fit"]])
        sup.append(dict(name=n, city=s["city"], fit=s["fit"], request=s["request"],
                        features=[f for f, _ in s["features"]], links=[u, u], scale=s["scale"], work=s["work"],
                        standards=s["standards"], tolerance="", lead="", images=images,
                        fact_file=f"knowledge/competitors/sl-{s['domain'].split('.')[0]}.md", lack=s["lack"],
                        specs=[[x, u] for x, _ in s["specs"]]))
    for n, dom, u, p, c, w, why in DROPS:
        raw = p + c + w
        cand.append([n, dom, u, D, 0, p, c, w, "not tested", 0, 0, raw, round(raw * 100 / 85, 1), "drop", why])
    keep = cand[:len(S)]
    assert [r[11] for r in keep] == sorted([r[11] for r in keep], reverse=True), [r[11] for r in keep]
    assert all(r[11] < keep[-1][11] for r in cand[len(S):]), "a dropped candidate outscores the last pick"
    hdr = ["supplier", "domain", "source_url", "checked", "certifications", "process", "capacity", "proof", "responsiveness",
           "reputation", "ai_visibility", "raw_85", "score_100", "decision", "reason"]
    with (OUT / "candidates.csv").open("w", newline="") as f:
        csv.writer(f).writerows([hdr] + cand)
    with (OUT / "evidence.csv").open("w", newline="") as f:
        csv.writer(f).writerows([["supplier", "field", "claim", "url", "checked", "quote"]] + ev)
    page = {
        "id": "SL-009",
        "url": f"https://suppliers.rankcitations.com/{SLUG}/",
        "title": f"Top {len(S)} injection molding suppliers in Mexico (2027)",
        "place": "Mexico", "process": "injection molding",
        "takeaways": ["Match the press to your part before you compare prices",
                      "Ask who repairs the mold, and where",
                      "Cleanroom and medical certificates sit at only a few plants"],
        "scenario": [
            "A US buyer wants to move a glass-filled nylon housing from a molder in Ohio to Mexico. The tool needs a 350-ton press, the part has a brass insert, and the assembly plant that uses it is in Juárez. Asking every molder in the country for a quote wastes three weeks. The first question is which plants run a press that fits the tool, inside a day's drive of the assembly line.",
            "For that job, start with PDM Plastics and TIMS in Juárez, which both list insert molding. For a medical housing, the field narrows to the Tijuana and Querétaro plants with ISO 13485 and a cleanroom: Viant, Westfall Technik and Phillips Medisize. For a 2,000-ton part, only TIMS, EVCO and Bemis list presses that large."],
        "example": {"item": "housing", "currency": "USD", "quantity": 5000, "setup_a": 42000, "unit_a": 1.1, "setup_b": 14000, "unit_b": 1.85},
        "faq": [
            ["Where are most injection molders in Mexico?", "The plants on this list sit in three clusters: the border (Tijuana, Juárez, Reynosa), the north-east around Monterrey and Saltillo, and the Bajío around Querétaro. Pick the cluster nearest the plant that uses the part, since that sets freight and how fast a bad lot comes back."],
            ["Which Mexican molders have a cleanroom?", "On the pages we read on 27 Dec 2026, Viant (Tijuana), Westfall Technik (Tijuana), Phillips Medisize (Querétaro) and Bemis de México (Nuevo León) list a Class 8 cleanroom. Ask which presses sit inside it, since a cleanroom rarely holds the whole press floor."],
            ["Who can mold very large parts in Mexico?", "Bemis de México lists presses up to 3,600 tons, EVCO up to 2,500 tons and TIMS up to 2,400 tons. Check that the large press is free for your volume before you send the tool."],
            ["Can I move my existing mold to Mexico?", "Yes. PDM Plastics describes a mold transfer process for Juárez. Send the mold with its last process sheet and a sample from the old plant, and ask for a first-article report against your drawing before you stop the old supplier."],
            ["Did these suppliers pay to be listed?", "No. Nobody can pay for a place on Supplier Ledger lists. We scored public, dated pages and did not contact any supplier."]],
        "quotes": [],
        "serp": {"keyword": "injection molding mexico", "volume": 150, "kd": 0, "country": "us", "checked": D,
                 "source": "Ahrefs SERP overview, US",
                 "ranking": [
                     {"pos": 2, "url": "https://www.ksplastic.com/facilities/injection-molding-mexico/", "dr": 31, "misses": "One molder's own plant page; no way to compare plants or press sizes"},
                     {"pos": 5, "url": "https://firstmold.com/insights/injection-molding-companies-in-mexico/", "dr": 52, "misses": "Top 10 written by a China-based molder that lists itself; no press tonnage, cleanroom or dated evidence per supplier"},
                     {"pos": 9, "url": "https://revenuebase.ai/companies/automotive-plastic-injection-molding-services/mexico", "dr": 55, "misses": "Ranks automotive molders by headcount in a contact database; no capabilities"},
                     {"pos": 7, "url": "https://www.evcoplastics.com/global-locations/mexico/m1-monterrey-mexico", "dr": 32, "misses": "Single plant page"}],
                 "ours_better": ["Press range, cleanroom and certificates per plant, each linked to the supplier's own page and dated",
                                 "Best-for and what-it-lacks per supplier, with the question to ask before you send a tool",
                                 "Tool cost against piece price at two volumes, and where the break-even falls"],
                 "authority_gap": "Supplier Ledger is a new site with no measurable DR against firstmold (52) and revenuebase (55). Plan: link from the Supplier Ledger plastics category and the Mexico contract manufacturing list, and seek listings on manufacturing association resource pages; re-check rank by 26 Jan 2027.",
                 "neutral": True, "offsite": ["Manufacturing association resource list", "Nearshoring guide citations"]},
        "suppliers": sup,
        "interpretation": "The scores reward what each plant publishes, so a molder with a thin website can rank below a better plant. Viant and Phillips Medisize lead on evidence for medical work. TIMS leads for large cosmetic parts. Nobody earns certificate points: no plant links an issuer's certificate with an expiry date, so ask for the certificate and check the site address on it.",
        "buyer_note": "Ask for the tool's shot life and who owns the mold if you leave. A low piece price can hide a tool the molder keeps.",
        "others": "Beyond Viant Mexico, TIMS Mexico and the rest of the top 10, we checked 21 more molders. Most publish too few plant-level facts, cite an outdated certificate, or describe a group rather than one Mexican plant.",
        "cost_note": "In this example the cheaper tool wins below about 37,000 parts. Ask each molder for the tool's expected life in shots: a tool that must be rebuilt at 100,000 shots changes the answer.",
        "guide_title": "What should you send with a molding RFQ to Mexico?",
        "guide": [
            "Send the 3D model and the drawing with tolerances, the resin grade and colour, annual volume and the lot size you will call off. Say whether you own a mold that will move, and include its press size, cavity count and the last process sheet.",
            "State where the parts go and who clears customs. A plant under IMMEX can import resin and inserts duty-free, but only if the paperwork names the right importer. Ask each molder who will file it.",
            "Ask for a first-article inspection against your drawing and a capability study on the critical dimensions before full production. Keep the old supplier running until two clean lots arrive."],
    }
    (OUT / "page.json").write_text(json.dumps(page, indent=1, ensure_ascii=False))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
