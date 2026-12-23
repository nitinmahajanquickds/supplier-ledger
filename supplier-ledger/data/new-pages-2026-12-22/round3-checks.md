# PR 309 round 3 · Supplier Ledger

All eight blocking checks exited 0. Each page has one expected S5 warning for the supplier-list exemption. No founder quotes or editorial scores were added.

Ran `python3 build_drafts.py --out <fresh-directory>` and quickads-page-agent 1.2.101 `python3 scripts/standard_check.py <page> --type listicle --brain ~/Code/88v-brain --static-root <fresh-directory>`. Temporary output paths below refer to that build.

## Changes by page

### SL-001 · /cnc-machining-suppliers-ohio/

Added supplier-list subtype and founder quote TODO only. Verified byte-for-byte against the previous draft build after removing the metadata line.

### SL-002 · /cnc-machining-suppliers-michigan/

Added supplier-list subtype and founder quote TODO only. Verified byte-for-byte against the previous draft build after removing the metadata line.

### SL-003 · /cnc-machining-suppliers-texas/

Added supplier-list subtype and founder quote TODO only. Verified byte-for-byte against the previous draft build after removing the metadata line.

### SL-004 · /contract-manufacturers-california/

Added supplier-list subtype and founder quote TODO only. Verified byte-for-byte against the previous draft build after removing the metadata line.

### SL-005 · /contract-manufacturers-mexico/

Added supplier-list subtype and founder quote TODO only. Verified byte-for-byte against the previous draft build after removing the metadata line.

### SL-006 · /ems-companies-india/

Added supplier-list subtype and founder quote TODO only. Verified byte-for-byte against the previous draft build after removing the metadata line.

### SL-007 · /contract-manufacturing-companies-india/

Added both metadata tags. Expanded the list from five to eight of 35 candidates. Added [Aequs](https://www.aequs.com/precision-machining/), [Azad Engineering](https://azad.in/manufacturing-capability/) and [Craftsman Automation](https://www.craftsmanautomation.com/capabilities.html) with dated capability evidence, buyer questions and scope gaps. Stored their three fact files with the draft. Checked [Bureau Veritas IN051654](https://www.aequs.com/wp-content/uploads/2026/01/AEQUS-AS9100-Certificate-Valid-Nov-2028.pdf) against its site appendix and counted the combined document once.

Removed false Maini and Dynamatic matches, unrelated evidence and stale search notes. Kept the out-of-scope candidates in the screening log. Replaced the Sansera banner with the machine lineup and three photos showing faces with two Aequs machining shots and a Happy Forgings lab station. Updated alt text, captions and evidence. Retained the standard author portrait.

Reduced the pre-FAQ guide to three paragraphs (145 words) covering connector clearance, a worked fit check and installed acceptance. Added a split-order cost FAQ.

### SL-008 · /forging-companies-india/

Added supplier-list subtype and founder quote TODO only. Verified byte-for-byte against the previous draft build after removing the metadata line.

## Blocking check output

### SL-001 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (50)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (5)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (2)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (3)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2767)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (10)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (A cutter approaches a stepped circular w)
PASS S6 in-use shot is not a homepage and names its source (A grinding wheel meets the workpiece.  M)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 66 pass, 0 fail, 1 warn
```

### SL-002 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (51)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (5)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (2)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (3)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2806)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (10)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (A robotic arm reaches into a machining c)
PASS S6 in-use shot is not a homepage and names its source (A dial indicator checks a feature on the)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 66 pass, 0 fail, 1 warn
```

### SL-003 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (49)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (5)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (2)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (3)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2736)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (10)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (A Specialty Machine operator works at a )
PASS S6 in-use shot is not a homepage and names its source (An operator stands beside the chuck of a)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 66 pass, 0 fail, 1 warn
```

### SL-004 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (51)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (5)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (2)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (3)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2691)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (10)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (Operators work along a row of benches wi)
PASS S6 in-use shot is not a homepage and names its source (An operator uses a monitor beside enclos)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 66 pass, 0 fail, 1 warn
```

### SL-005 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (48)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (5)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (3)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (3)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2697)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (10)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (Operators sit at adjacent assembly stati)
PASS S6 in-use shot is not a homepage and names its source (Operators work along the Guadalajara ass)
PASS S6 in-use shot is not a homepage and names its source (An IMA operator uses a handheld power to)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 67 pass, 0 fail, 1 warn
```

### SL-006 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (50)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (5)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (3)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (3)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2612)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (10)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (Operators work at facing benches along a)
PASS S6 in-use shot is not a homepage and names its source (Operators assemble wiring below illustra)
PASS S6 in-use shot is not a homepage and names its source (An Avalon technician works on a populate)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 67 pass, 0 fail, 1 warn
```

### SL-007 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (54)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (5)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (2)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (4)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2783)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (8)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (Coolant sprays across a clamped part as )
PASS S6 in-use shot is not a homepage and names its source (A cutting tool contacts a rotating shaft)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 66 pass, 0 fail, 1 warn
```

### SL-008 · exit 0

```text
PASS S0 <meta name="page-standard" content="v1"> (found "v1")
PASS S0 <meta name="page-type"> is one of comparison, listicle, guide, tool, tool-hub, landing, hub (found "listicle")
PASS S1 exactly one H1 (found 1)
PASS S1 2027 in title and H1
PASS S2 byline block (.byline) present
PASS S2 byline sits above the TL;DR
PASS S2 byline photo present
PASS S2 byline has a <time datetime> date
PASS S2 byline has a short bio, 2 to 3 lines (40 words in the block)
PASS S3 #tldr 40 to 100 words (52)
PASS S3 #tldr says who we are and what the verdict rests on
PASS S3 #takeaways 3 to 6 bullets (3)
PASS S4 4+ folding sections <details class="sec"> (4)
PASS S4 first two sections open
PASS S4 each section summary holds its H2
PASS S4 #tldr is never folded
PASS S4 #takeaways is never folded
PASS S4 #verdict is never folded
WARN S5 3+ founder quotes, 350+ words (0 quotes, 0 words) [supplier-list exemption: warning until a quote is added]
PASS S5 every quote has data-src
PASS S6 3+ screenshots with a dated caption (6)
PASS S6 2+ screenshots of the product in use, data-kind="in-use" (3)
PASS S16 no near-duplicate screenshots on the page (image hash)
PASS S16 screenshots readable: 800 px wide or more
PASS S16 screenshot images opened for the size and duplicate checks
PASS S16 each screenshot sits beside the claim it proves (caption of 8+ words sharing terms with the text before it)
PASS S16 screenshots not already used on another of our pages (library index)
PASS S6 tables not clipped (no overflow:hidden or border-radius on <table>)
PASS S6 #faq 3 to 8 questions (3)
PASS S6 #sources with dates
PASS S6 no nofollow, sponsored or ugc links
PASS S7 2,500+ words outside tables (2712)
PASS S7 no em dashes (page content; site footer, nav and related cards excluded)
PASS S7 no "beta"
PASS S8 table body text contrast 4.5:1 or better
PASS S9 ranking study present (<script type="application/json" id="serp-study">)
PASS S9 3+ ranking pages recorded (3)
PASS S9 what each top page misses
PASS S9 3+ ways ours is better
PASS S9 study checked in the last 30 days (2026-12-22)
PASS S10 feature study present (<script type="application/json" id="feature-study">)
PASS S10 2+ products studied (10)
PASS S10 each product: access route, 2+ has, 1+ lacks, evidence on each
PASS S10 2+ unique features of ours, each tied to a gap seen in the others (2)
PASS S10 TL;DR names our unique features
PASS S10 feature study checked in the last 30 days (2026-12-22)
PASS S11 no affiliation or ownership line ("not affiliated", "owned by", "88 Ventures") outside the footer
PASS S11 no retired or wrong facts
PASS S11 $500M appears only in the byline (Nitin's career figure; a repeated author box with the same bio is fine)
PASS S11 no guarantee of ROAS, CPA, leads, rank, revenue or inquiries
PASS S17 no work notes in visible text (headless, search excerpt, read in part, our fetch/screenshot tool, couldn't load)
PASS S17 no tool-trouble wording (could not read/open, bot check, timed out); say what the reader can rely on instead, or list the phrase in <meta name="worknote-ok">
PASS S3 #tldr says who it's not for
PASS S8 table headers bold (>=600: 700) and larger than body (17.0 vs 15.0px)
PASS S6 in-use shot is not a homepage and names its source (A technician stands beside a vertical te)
PASS S6 in-use shot is not a homepage and names its source (A machining line runs alongside the mark)
PASS S6 in-use shot is not a homepage and names its source (Glowing parts sit together on the heat t)
PASS S12 no vague table cells (Good, Fast, Great...)
PASS S9 serp-study records the demand: keyword, volume, kd
PASS S13 Pangram result recorded as <meta name="ai-check"> (score or "unscored"; warn only) (unscored)
PASS S14 serp-study.honest_pick: we are an honest top-3 pick for this persona, or serp-study.neutral on a neutral site (else narrow the 'best for' angle)
PASS S14 serp-study.offsite: the off-site pair for the outreach queue (listicle, review profile, Reddit or YouTube)
PASS S10 each product links its competitor fact file (88v-brain knowledge/competitors/<name>.md)
PASS S15 each section opens with a self-contained answer (60 words or less, names the product)
PASS T2 #method: how we ranked
PASS T2 table.picks at a glance
PASS T2 5+ section.entry blocks
PASS T2 #verdict: how to choose
page standard v1: 67 pass, 0 fail, 1 warn
```
