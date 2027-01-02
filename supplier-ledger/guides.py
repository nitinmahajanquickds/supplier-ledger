"""Editorial benchmark and sourcing guides for Supplier Ledger (/guides/).

All guides follow plain-HTML evidence standards: dated numbers, zero em dashes,
zero ownership disclaimers, and normal followed links.
"""

GUIDES = [
    {
        "slug": "us-manufacturing-ai-visibility-benchmark-2027",
        "title": "2027 US Custom Manufacturer AI Visibility Benchmark (56,083 Plants)",
        "desc": "Benchmark of 56,083 US and Canadian custom manufacturers across 12 AI-readability checks: vertical scores, 12-state rankings, and what sourcing teams miss.",
        "date": "2027-01-01",
        "summary": "An audit of 56,083 North American custom manufacturers across 12 technical AI-readability checks found that 0 plants scored 10/12 or higher and 76% to 90% in every major vertical scored 5/12 or lower.",
        "body": """<h1>2027 US Custom Manufacturer AI Visibility Benchmark (56,083 Plants)</h1>
<p class="lede">Published 1 Jan 2027 · Based on 56,083 audited North American custom manufacturing websites and a 96-answer AI sourcing scan across ChatGPT, Perplexity, Google AI Mode, and Google AI Overviews.</p>
<div class="box"><b>TL;DR:</b> Across 56,083 North American machine shops, metal fabricators, injection molders, and PCB assemblers audited on 12 structured technical checks, <b>0 plants scored 10/12 or higher</b>. Over 76% in every major vertical scored 5/12 or lower because machine lists, tolerances, alloys, and ISO/AS9100 certificates were locked inside PDFs or missing from plain HTML.</div>

<h2>1. Vertical-by-vertical AI readiness scores</h2>
<p>Every manufacturer website was evaluated on 12 concrete procurement facts that AI engines look for when answering buyer prompts: process lists, machine envelopes, stated tolerances, alloy/resin grades, certifications, inspection equipment, secondary finishing, volume ranges, lead times, sample parts, geographic service area, and direct RFQ intake.</p>
<div class="tablewrap"><table>
<thead><tr><th>Manufacturing Vertical</th><th>Audited Plants</th><th>Scoring 5/12 or Lower</th><th>Plants Scoring 10/12+</th></tr></thead>
<tbody>
<tr><td><a href="/cnc-machining/">CNC Machining</a></td><td>5,994</td><td>86.7%</td><td>0</td></tr>
<tr><td><a href="/metal-fabrication/">Metal Fabrication</a></td><td>4,184</td><td>87.9%</td><td>0</td></tr>
<tr><td><a href="/pcb-assembly/">PCB Assembly (PCBA)</a></td><td>2,092</td><td>76.2%</td><td>0</td></tr>
<tr><td><a href="/injection-molding/">Injection Molding</a></td><td>2,049</td><td>83.2%</td><td>0</td></tr>
<tr><td><b>All Audited North American Plants</b></td><td><b>56,083</b></td><td><b>&gt;84%</b></td><td><b>0</b></td></tr>
</tbody></table></div>

<h2>2. Twelve-state manufacturing AI readiness ranking</h2>
<p>Midwestern precision hubs scored slightly ahead of Sunbelt manufacturing states, yet even the top-ranked state (Illinois at 4.11/12) averaged barely one-third of the basic technical facts buyers ask AI engines to verify.</p>
<div class="tablewrap"><table>
<thead><tr><th>Rank</th><th>State</th><th>Average Score (out of 12)</th><th>Supplier Ledger Directory</th></tr></thead>
<tbody>
<tr><td>1</td><td>Illinois</td><td>4.11 / 12</td><td><a href="/cnc-machining/illinois/">Illinois CNC shops</a></td></tr>
<tr><td>2</td><td>Ohio</td><td>4.06 / 12</td><td><a href="/cnc-machining/ohio/">Ohio CNC shops</a></td></tr>
<tr><td>3</td><td>Minnesota</td><td>4.04 / 12</td><td><a href="/cnc-machining/minnesota/">Minnesota CNC shops</a></td></tr>
<tr><td>4</td><td>Wisconsin</td><td>4.03 / 12</td><td><a href="/cnc-machining/wisconsin/">Wisconsin CNC shops</a></td></tr>
<tr><td>5</td><td>Texas</td><td>3.95 / 12</td><td><a href="/cnc-machining/texas/">Texas CNC shops</a></td></tr>
<tr><td>6</td><td>California</td><td>3.91 / 12</td><td><a href="/cnc-machining/california/">California CNC shops</a></td></tr>
<tr><td>7</td><td>Michigan</td><td>3.87 / 12</td><td><a href="/cnc-machining/michigan/">Michigan CNC shops</a></td></tr>
<tr><td>8</td><td>Pennsylvania</td><td>3.83 / 12</td><td><a href="/cnc-machining/pennsylvania/">Pennsylvania CNC shops</a></td></tr>
<tr><td>9</td><td>Indiana</td><td>3.78 / 12</td><td><a href="/injection-molding/indiana/">Indiana molding shops</a></td></tr>
<tr><td>10</td><td>New York</td><td>3.77 / 12</td><td><a href="/cnc-machining/new-york/">New York CNC shops</a></td></tr>
<tr><td>11</td><td>Florida</td><td>3.47 / 12</td><td><a href="/injection-molding/florida/">Florida molding shops</a></td></tr>
<tr><td>12</td><td>Georgia</td><td>3.36 / 12</td><td><a href="/metal-fabrication/georgia/">Georgia metal fab shops</a></td></tr>
</tbody></table></div>

<h2>3. Where AI engines actually pull supplier shortlists</h2>
<p>In a 25 Nov 2026 scan of 96 industrial buyer answers across ChatGPT, Perplexity, Google AI Mode, and Google AI Overviews, individual manufacturer websites accounted for <b>67.1% of all cited sources</b>. Directories still appear on broad category questions (Thomasnet in 18 of 96 answers, IQS Directory in 7, ensun in 6), while technical prompts specifying tolerances, alloys, or AS9100/ISO 13485 certifications pull straight from shop pages.</p>

<h2>4. How to use this benchmark</h2>
<ul>
<li><b>For procurement engineers:</b> Browse verified US suppliers by process, state, and stated certification on <a href="/categories/">Supplier Ledger</a>, where every capability quote links back to the supplier's own site.</li>
<li><b>For custom manufacturers:</b> Read the full <a href="https://b2bleadsfromai.com/reports/us-manufacturing-ai-marketing-2027">2027 US Manufacturing AI Marketing Report</a> or run a <a href="https://b2bleadsfromai.com/scan">free AI visibility scan</a> to see which capabilities your site is missing.</li>
</ul>""",
    },
    {
        "slug": "how-procurement-and-ai-vet-us-manufacturers",
        "title": "How Procurement Teams and AI Engines Vet US Contract Manufacturers",
        "desc": "Practical sourcing checklist showing the 8 technical signals buyers and AI search engines verify before shortlisting a US CNC, molding, or metal fab plant.",
        "date": "2027-01-01",
        "summary": "Procurement engineers and AI search engines look for the same eight verifiable signals before adding a US contract manufacturer to an RFQ shortlist.",
        "body": """<h1>How Procurement Teams and AI Engines Vet US Contract Manufacturers</h1>
<p class="lede">Published 1 Jan 2027 · Sourcing checklist for OEM engineers vetting US machine shops, fabricators, injection molders, and electronics assemblers.</p>
<div class="box"><b>TL;DR:</b> Sourcing engineers and AI search engines reject vague marketing claims. Before issuing a print package, verify eight concrete facts on the supplier's own website and registrar records: exact machines and travels, held tolerances, material grades, active certification scope, inspection metrology, federal registration (SAM.gov), volume fit, and direct RFQ turnaround.</div>

<h2>The 8-point supplier verification checklist</h2>
<ol class="steps">
<li><b>Process and machine envelope:</b> Confirm axis count (3-axis, 5-axis, Swiss turning, wire EDM), max table travel, press tonnage, or SMT line count directly on the supplier's site rather than a generic directory summary.</li>
<li><b>Stated tolerances:</b> Look for explicit numbers (for example, +/-0.0005 inch on CNC or +/-0.002 inch on sheet metal) tied to specific equipment.</li>
<li><b>Material and alloy experience:</b> Verify the shop regularly cuts or molds your exact grade (6061/7075 aluminum, 304/316 stainless, Inconel, titanium, PEEK, liquid silicone).</li>
<li><b>Current quality certificates:</b> A badge on a homepage is never proof. Check for stated <a href="/cnc-machining/as9100/">AS9100</a>, <a href="/injection-molding/iso-13485/">ISO 13485</a>, <a href="/cnc-machining/itar-registered/">ITAR</a>, or ISO 9001 scope, then request the current registrar PDF before awarding a PO.</li>
<li><b>Inspection and metrology:</b> Confirm CMM availability, optical comparators, X-ray/AOI for PCB assembly, and first-article inspection (AS9102) support.</li>
<li><b>Federal registration and ownership:</b> For defense and aerospace work, verify active CAGE code, UEI, and NAICS codes against public SAM.gov extracts (shown automatically on matching Supplier Ledger profiles).</li>
<li><b>Order quantity and lead-time fit:</b> Match prototype vs. high-volume production runs to avoid paying production setup overhead on a 10-piece order or stalling a 10,000-piece blanket order in a prototype shop.</li>
<li><b>Direct technical RFQ handling:</b> Confirm STEP, IGES, and PDF print upload with direct estimator follow-up instead of a multi-layer broker.</li>
</ol>

<h2>Start your shortlist with sourced evidence</h2>
<p>Every profile on Supplier Ledger quotes the manufacturer's own website with a direct page link and check date, alphabetical with zero paid placement. Browse by <a href="/cnc-machining/">CNC machining</a>, <a href="/metal-fabrication/">metal fabrication</a>, <a href="/injection-molding/">injection molding</a>, or <a href="/pcb-assembly/">PCB assembly</a>.</p>
<p>Suppliers looking to make those eight technical signals readable to ChatGPT and Google AI can run a <a href="https://b2bleadsfromai.com/scan">free category scan at B2B Leads from AI</a>.</p>""",
    },
    {
        "slug": "how-contract-manufacturers-get-cited-in-ai-search",
        "title": "How Contract Manufacturers Get Cited in ChatGPT and Google AI (2027)",
        "desc": "Step-by-step technical guide for US machine shops and factories to fix the plain-HTML capability gaps that keep them out of ChatGPT and Google AI shortlists.",
        "date": "2027-01-01",
        "summary": "Individual manufacturer websites drive 67.1% of AI sourcing citations, yet over 84% of US plants hide their machines, tolerances, and certifications from crawlers.",
        "body": """<h1>How Contract Manufacturers Get Cited in ChatGPT and Google AI (2027)</h1>
<p class="lede">Published 1 Jan 2027 · Technical playbook for US custom manufacturers that want engineers to find their shop in default AI answers.</p>
<div class="box"><b>TL;DR:</b> In a 96-answer scan across ChatGPT, Perplexity, Google AI Mode, and Google AI Overviews, individual manufacturer websites supplied 67.1% of all cited sources. Yet across 56,083 audited North American factories, 0 scored 10/12 or higher on AI readability. Moving equipment lists, tolerances, alloys, and certifications out of PDFs into plain HTML fixes the gap.</div>

<h2>Why good factories stay invisible in ChatGPT</h2>
<p>Many 20-year-old US shops have strong 5-axis mills, AS9100 certification, and loyal OEM customers, yet ChatGPT skips them when an engineer asks for a regional supplier. Three website habits cause almost every miss:</p>
<ul>
<li><b>Capabilities trapped in PDFs or images:</b> Uploading a scanned equipment list PDF or a JPEG ISO certificate logo hides those facts from most AI retrieval pipelines.</li>
<li><b>One generic "Services" page:</b> Putting CNC machining, welding, assembly, and powder coating into four bullet points on one page gives AI engines zero technical proof to cite.</li>
<li><b>Conflicting third-party listings:</b> Outdated addresses, missing process tags, or unclaimed profiles across Thomasnet, IQS Directory, Google Business Profile, and <a href="/categories/">Supplier Ledger</a> reduce citation confidence.</li>
</ul>

<h2>The 5-step technical fix (in-house or done-for-you)</h2>
<ol class="steps">
<li><b>Publish one plain-HTML page per core process:</b> Separate 5-axis CNC, Swiss turning, sheet metal, injection molding, and PCB assembly onto distinct URLs.</li>
<li><b>Put equipment and travels in a real HTML table:</b> List machine models, max X/Y/Z travels, spindle tapers, press tonnages, and CMM inspection gear as selectable text.</li>
<li><b>State tolerances, alloys, and certification numbers plainly:</b> Write out exact tolerance bands, alloy grades, and ISO/AS9100/ITAR scope in body copy alongside downloadable certificate PDFs.</li>
<li><b>Verify your free third-party profiles:</b> Claim and align your free profiles on Google Business Profile, Thomasnet, IQS Directory, and check your free listing on <a href="/">Supplier Ledger</a>.</li>
<li><b>Track weekly buyer prompts:</b> Test 10 real sourcing prompts monthly across ChatGPT and Google AI to confirm your shop is named alongside local competitors.</li>
</ol>

<h2>Check where your shop stands</h2>
<p>You can implement all five steps in-house with your web developer, or use a specialized done-for-you service such as <a href="https://b2bleadsfromai.com/">B2B Leads from AI</a> ($990/month, months 1 to 3 paid build, under 3 AI inquiries free from month 4). Start by running a <a href="https://b2bleadsfromai.com/scan">free AI visibility scan</a> on your manufacturing category, and review your public profile on <a href="/categories/">Supplier Ledger</a>.</p>""",
    },
]


def links_html():
    items = "".join(
        f'<li><a href="/guides/{g["slug"]}/">{g["title"]}</a><span>{g["summary"]}</span></li>'
        for g in GUIDES
    )
    return (
        '<h2>Sourcing &amp; AI visibility guides</h2>'
        f'<div class="box"><ul class="sample">{items}</ul>'
        '<p><a href="/guides/">All Supplier Ledger guides</a></p></div>'
    )


def llms_lines(site_url):
    lines = ["## Guides"]
    for g in GUIDES:
        lines.append(f'- [{g["title"]}]({site_url}/guides/{g["slug"]}/)')
    return lines
