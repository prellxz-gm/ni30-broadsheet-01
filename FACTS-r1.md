# FIX LOG — 5 Dec ~06:30 WITA (OPT1 builder, approach A: refine incumbent D1; fact-check verdicts 06:15 WITA, 3 Dec UTC only)
# - HERO 2 REFRAMED to lead with the fresh 3 Dec story: "Drone hits Kyiv mall: 4 killed" — deck "Third straight daylight raid: a drone hits Kyiv's Oasis mall, 4 killed, 23–29 hurt. A day earlier, 24 were killed across Ukraine." (AP · Ukraine Interior Ministry; M1 research). NOT "5 killed / 31 hurt" (Rank 1 family wording, unverified in our research). WHY IT MATTERS strip unchanged.
# - Panel 4 CLIPPER CONFIRMED: NASA confirmed 3 Dec 20:14 UTC, 3,228 km up, spacecraft in good shape, all 9 instruments active, on track for Europa 2030 (NASA blog + AP). Headline "Europa Clipper completes Earth flyby"; body shortened to fit 2 lines at 7pt: "NASA's 6,000 kg craft passes 3,228 km up; all 9 instruments active, bound for Jupiter 2030." ("west of Africa" dropped from body — map caption carries it.) CLIPPER_STATUS constant = "COMPLETED FLYBY · 20:14 UTC · 3,228 KM UP"; rendered source line shortened to "COMPLETED 20:14 UTC — NASA" because the full string is 215px at 7pt vs the 145px source slot — the OLD line already clipped at "— NA" (spilled into panel 5). Badge DUE → CONFIRMED (data field; small panels don't render badges). IN NUMBERS label → "EUROPA CLIPPER COMPLETES EARTH FLYBY"; timeline TONIGHT → "Clipper completes flyby, 20:14 UTC"; map caption → "Clipper flew by west of Africa, 20:14 UTC — gold star."
# - Panel 6 HUANG: body now the under-oath admission, verbatim quote: 'Under oath: "I do believe computers are being smuggled with our chips in it."' (Le Monde, Senate Banking Committee 3 Dec 15:00 UTC; also "I did not see clearly enough"). "He concedes" dropped from the intro so the quote fits 2 lines at 8pt in full — the longer "Under oath, he concedes: ..." version truncated "in it." at the 7pt floor. Headline unchanged.
# - Panel 10 INDIA (replaces UN Lebanon): kicker "10 · ASIA — INDIA — POLITICS" (number kept 10 to stay consistent 4–15). Headline "India votes to expand parliament to 850 seats". Body (fit-shortened, 2 lines at 7pt): "Rajya Sabha passes bills 177–65; Lok Sabha 543 → 850, 33% reserved for women." Full facts: Rajya Sabha passed 3 Dec 177–65 (Constitution 132nd Amendment + Delimitation Second + UT Laws Amendment Second bills); Lok Sabha passed 1 Dec 363–166; ceiling 543 → 850, assemblies to 650, 33% women's reservation after fresh delimitation; needs ratification by ≥ half of state legislatures + presidential assent. Source JAGRAN JOSH · DAILY JAGRAN. Scene reuses the kimkeonhee parliament-like building (same scene as panel 9 — no new scene kind invented). Lebanon war-crimes story moved to ALSO 33 (condensed).
# - ALSO 32: "Two US soldiers killed in Jordan rollover — US ARMY" (U.S. Army Central: 3 Dec, singular non-tactical vehicle accident in Jordan, single-vehicle rollover, NOT combat, under investigation, names withheld — NO names printed). Replaces "NASA astronaut call closes tonight".
# - ALSO 33: "UN: Israel likely committed war crimes in Lebanon — OHCHR" (condensed from old panel 10: 3,798+ dead, 23,000 homes lost; UN report finds reasonable grounds on both sides). Replaces "Day of Persons with Disabilities marked".
# - MAP PINS: label offsets added (LABEL_OFF) — PARIS below-left of pin 7, SEOUL below pin 8, BEIJING above pin 3 (its label was half-covered by pin 8's circle). All six labels now legible; verified by 3x crop. Pre-existing, NOT fixed (out of scope, pin positions untouched): pin 2/15 circles overlap each other; pin 14's circle sits on the RIYADH label.
# - main.py NOT touched (stdlib-only tetap). Story count still 33 (swaps only, no adds).
# FIX LOG — 4 Dec ~01:35 WITA (fix agent #2, micro-fix; tap dap 01:19 "Gas, proses D1 sampai submit kalau gate lolos")
# - Panel 13 Haiti: kalimat kedua jadi "2,500 Salvadoran troops sent since Oct." — kata benda ditambahkan (angka 2.500 tetap: total deployment El Salvador sejak akhir Okt, AP + France 24). Kalimat pertama dipersingkat jadi "Haitian forces join Salvadorans in push." AGAR MUAT 2 BARIS — versi literal ("...to retake Carrefour. 2,500 Salvadoran troops sent since Oct.") terpotong jadi 3 baris di fit() dan "Oct." hilang; fakta tidak berubah (headline panel tetap "Haiti push to retake Carrefour"). Render 8pt, 2 baris, crop-zoom 6x terverifikasi lengkap.
# - Panel 7 Bitcoin: "quantum fears" → "crypto security fears" — body jadi "Lowest since August 2024 as NSA, Cloudflare warnings stoke crypto security fears." sesuai headline CoinDesk 3 Des kata-per-kata ("...stoke crypto security fears"). Headline panel TIDAK diubah ("Bitcoin falls 11% to ~$52,000"). Render 7pt (sama seperti sebelumnya), 2 baris, crop-zoom 6x terverifikasi lengkap.
# - Panel 11 Nepal: PIXEL-VERIFIED 5,366 (crop-zoom 6x body: "the toll rises to 5,366." — digit 6 jelas, bukan 9) — evaluator "5,396" adalah salah baca, TIDAK diubah, tidak ada perbaikan spacing/ukuran yang diperlukan. Angka tetap AP·BBC.
# FIX LOG — 4 Dec ~01:30 WITA (fix agent, per koordinator; tap dap 01:19 "Gas, proses D1 sampai submit kalau gate lolos")
# - ALSO 21 Sri Lanka: PIXEL-VERIFIED 465 (crop-zoom entry.png 4x: "rises to 465; 366 missing" jelas terbaca) — evaluator "455" adalah salah baca, TIDAK diubah. Sumber DMC 3 Des 10:00 tetap.
# - ALSO 22 Mackay: M5.2 → M5.3, sumber GFZ → GA. GA awal 5.2 lalu revisi ke 5.3 (event ga2026xwubpf, 12:21 AEST, depth 5 km, offshore near Seaforth / Lindeman & Smith islands; largest in area in 10 years — ABC/GA via search 4 Des).
# - Panel 15: body DIPISAH jadi 2 kalimat ("No breakthrough in Abu Dhabi. Separately, Putin meets Witkoff and Kushner for 5 hours.") — Abu Dhabi dan pertemuan Moskow kini dua peristiwa terpisah, bukan satu. (Dipersingkat agar muat 2 baris panel — versi panjang terpotong saat render pertama.)
# - Panel 13 Haiti: angka 2.500 TERVERIFIKASI (AP: Bukele "recently deployed some 2,500 troops to Haiti"; France 24: "At the end of October, El Salvador sent 2,500 military personnel") — tapi 2.500 adalah TOTAL deployment sejak akhir Okt, bukan jumlah yang ikut push Carrefour; body ditulis ulang agar scopenya benar + sumber DAILY SUMMARY → AP · FRANCE 24.
# - Panel 7 Bitcoin: TIDAK diubah — atribusi "NSA and Cloudflare warnings" TERVERIFIKASI kata-per-kata dari headline CoinDesk 3 Des ("Bitcoin price hits two-year low as NSA, Cloudflare warnings stoke crypto security fears"). Nuansa: NSA/CISA/White House joint statement bilang tidak ada "immediate and widespread threat"; tidak ada bukti jaringan Bitcoin compromised (CoinDesk).
# - Panel 10 UN Lebanon: body DIURUT ULANG (toll dulu, "reasonable grounds" kemudian) agar angka 3,798+ tidak berdampingan dengan frasa "reasonable grounds" — mencegah salah baca "3,798 reasonable". Fakta tidak berubah.
# - Panel 5 Houthi: "second tower strike in 9 days" TERVERIFIKASI, TIDAK diubah — 24 Nov tower financial district 11 hurt; 3 Des Olaya tower debris 4 hurt (24 Nov → 3 Des = 9 hari; Reuters/AFP via search 4 Des).
# - Panel 14 Epstein: TIDAK diubah (benar, terverifikasi 6+ sumber).
# - main.py TIDAK disentuh (stdlib-only tetap).
#
# FACTS — D1 "Dense Accurate Broadsheet" (ni30, r1-broadsheet)
# Every headline / number printed on entry.png, with its source.
# Research base: NEWS-RESEARCH-REFRESH.md + COMPETITIVE-INTEL-REFRESH.md
# (~/workspace/makefun/news-image-20261203/) + live web checks 4 Dec ~01:00 WITA.
# All dates are the day the event happened or was first reported (3 Dec 2026)
# unless the panel itself says otherwise (DATE CHECK reframes the 1–2 Dec items).

## Masthead / strips
- "Thursday 3 December 2026" — competition day.
- IN NUMBERS: 224 (Mauritania, disputed — BBC); 24 (Ukraine 2 Dec toll, Kyiv 10 —
  Ukraine Interior Ministry via AP); 2.05°C (November above pre-industrial —
  Copernicus, attributed, NO "first month past 2°C" claim); 20:14 UTC (Europa
  Clipper COMPLETES Earth flyby — NASA confirmed 5 Dec, see panel 4); -11% Bitcoin to ~$52,000, lowest since Aug 2024
  (CoinDesk); $95 Brent after 5th Hormuz mine strike (Reuters).
- Timeline: OVERNIGHT Kim's train leaves Tianjin (Reuters, Wed night);
  MORNING drone hits Kyiv Oasis mall (AP); MIDDAY Nepal declares 3,915 dead
  (NDRRMA, Thu); AFTERNOON Huang testifies 15:00 UTC (USA Today live);
  EVENING Denmark signs French pact (Reuters/Élysée, 3 Dec Paris);
  TONIGHT Clipper completes flyby, 20:14 UTC (NASA, confirmed).

## Heroes
1. MAURITANIA — "Boat toll put at 224 off Mauritania". Boat carrying 395
   capsized off Mauritania (1 Dec); Senegalese official tells the BBC 224
   feared dead, 171 survived; IOM has confirmed only 4 — toll disputed.
   Source: BBC. Badge REPORTED. (Framing "toll disputed" per rank-1 style;
   NOT excluded to DATE CHECK.)
2. KYIV — "Drone hits Kyiv mall: 4 killed". 3 Dec morning: Russian drone hits
   the Oasis mall, Obolon, Kyiv — 4 killed at the mall (+1 elsewhere in Kyiv
   = 5 in Kyiv 3 Dec), 23–29 hurt; third straight day of daylight raids.
   Context, second sentence: 2 Dec toll = 24 across Ukraine (Kyiv 10,
   Kharkiv 6, Zaporizhzhia 4; 90+ hurt — Ukraine Interior Ministry, AP).
   NEVER "24 dead in Kyiv", NEVER "8 dead", NEVER "25", NEVER "5 killed at
   the mall" / "31 hurt" (Rank 1 family wording, not verified in our
   research). Source: AP · UKRAINE INTERIOR MIN. Badge CONFIRMED.
   OPT1 5 Dec: reframed from "Kyiv counts its dead: 24" (which led with
   Wednesday's toll) to lead with the mall strike, per Top 1/2/3/10 audit.
3. KIM — "Kim heads home by train". First state visit to China in 44 years
   (first since Kim Il Sung, 1982), 1–3 Dec; Tianjin tour 3 Dec, train left
   Tianjin Wed night; China MFA confirms visit "had concluded". Border
   crossing Dandong–Sinuiju NOT confirmed — not claimed. No deal announced.
   Source: Reuters · KCNA. Badge CONFIRMED.

## Small panels 4–15
4. CLIPPER — "Europa Clipper completes Earth flyby". Closest approach
   3 Dec 20:14 UTC, 3,228 km up, west of Africa; NASA's 6,000 kg craft,
   gravity assist to Jupiter, arrival 2030; all 9 science instruments
   active for calibration; spacecraft in good shape, operating normally.
   CONFIRMED 5 Dec 06:15 WITA (NASA blog + AP) — status now COMPLETED,
   not scheduled. Source: NASA. Badge CONFIRMED (was DUE).
   OPT1 5 Dec: headline/body/numbers/timeline/map-caption all past tense;
   body fit-shortened (see fix log); rendered source line shortened
   (full CLIPPER_STATUS string cannot fit the 145px slot).
5. RIYADH — "Houthi debris hits Riyadh tower; 4 hurt". Debris fell on an
   Olaya tower 2 Dec 22:59 UTC (3 Dec 01:59 Riyadh), 4 hurt (2 Saudi, 2
   Egyptian); 1 cruise missile intercepted; 2nd strike on a Riyadh
   commercial tower in 9 days. Source: Reuters. CONFIRMED.
   FIX 4 Dec: prior strike verified — 24 Nov tower in the financial
   district, 11 hurt (Reuters/AFP); 3 Dec Olaya tower debris, 4 hurt
   (2 Saudi, 2 Egyptian). 24 Nov → 3 Dec = 9 days. Text unchanged.
6. HUANG — "Huang: 'I did not see clearly enough'". Nvidia CEO Jensen Huang
   testifies to Senate Banking Committee 3 Dec 10:00 ET (15:00 UTC): denies
   lying ("It was not a lie…"), admits advanced chips reached China,
   "I did not see clearly enough, until recently, Nvidia's place in
   geopolitics". First public testimony since resigning 12 Nov / reinstated
   11 days later. Source: USA Today live · Reuters. CONFIRMED.
   OPT1 5 Dec: body now the under-oath admission (Le Monde): 'Under oath:
   "I do believe computers are being smuggled with our chips in it."'
   — reversing earlier denials. Headline unchanged.
7. BITCOIN — "Bitcoin falls 11% to ~$52,000". -11% since midnight UTC to
   ~$52,000–52,033 (Coinbase low $52,033.31, 09:00 UTC), lowest since
   5 Aug 2024; ETH/XRP -10%. Trigger: NSA/CISA/White House advisory 2 Dec
   on post-quantum migration. Source: CoinDesk. CONFIRMED.
   FIX 4 Dec: attribution VERIFIED verbatim — CoinDesk 3 Dec headline:
   "Bitcoin (BTC) price hits two-year low as NSA, Cloudflare warnings
   stoke crypto security fears". Nuance (same CoinDesk piece): the joint
   NSA/CISA/White House statement said no "immediate and widespread
   threat"; Cloudflare CEO Prince flagged RSA/ECC; no public evidence
   the Bitcoin network was compromised. FIX 4 Dec ~01:35: panel body
   changed "quantum fears" → "crypto security fears" to match the
   verified CoinDesk headline verbatim; headline unchanged.
8. DENMARK–FRANCE — "Denmark signs up to French nuclear pact". PM Frederiksen
   + Pres. Macron sign declaration of intent / forward-deterrence cooperation
   in Paris 3 Dec; ~12 European allies in; no nukes on Danish soil; France
   keeps full control of any use. Source: Reuters · Élysée. CONFIRMED.
9. KIM KEON HEE — "Ex-first lady's 5-year term upheld". South Korea Supreme
   Court upholds 5-year term (luxury gifts for favours) 3 Dec; + 4-year term
   (19 Nov, Deutsch Motors/Unification Church) = 9 years total; fine
   24.4m won. Falls on the 2nd anniversary of Yoon's martial-law declaration
   (3 Dec 2024). Source: Reuters · AP. CONFIRMED.
10. INDIA DELIMITATION — "India votes to expand parliament to 850 seats".
    Rajya Sabha passed 3 Dec, 177–65: Constitution (132nd Amendment) Bill +
    Delimitation (Second) Bill + UT Laws (Amendment) Second Bill. Lok Sabha
    passed 1 Dec (363–166). Effect: Lok Sabha ceiling 543 → 850 seats,
    state assemblies up to 650, 33% women's reservation after fresh
    delimitation; needs ratification by ≥ half of state legislatures +
    presidential assent. Source: JAGRAN JOSH · DAILY JAGRAN. CONFIRMED.
    OPT1 5 Dec: replaces the UN Lebanon panel (moved to ALSO 33, condensed).
    Panel body is the fit-shortened form; full facts here.
11. NEPAL — "Nepal declares 3,915 flood missing dead". NDRRMA, Thu 3 Dec:
    3,915 missing since the 26 Aug glacial floods declared dead (3,292 Nepali
    + 623 foreigners, 19 countries); toll rises to 5,366 (from 1,451
    confirmed). Verified live 4 Dec ~01:00 WITA: AP via weather.com,
    BBC, Reuters. Source: AP · BBC. CONFIRMED.
    FIX 4 Dec ~01:35: PIXEL-VERIFIED 5,366 via 6x crop-zoom of the new
    entry.png ("the toll rises to 5,366." — digit 6 clearly legible, not
    9); evaluator "5,396" was a misread. Text unchanged.
12. HORMUZ — "Tanker hits mine in Hormuz — 5th this week". Tanker explodes
    and burns in eastern Strait of Hormuz 3 Dec (IRGC); 5th ship claimed
    mined this week; Brent ~$95.33 Wed, ~$93.60 Thu morning. Source:
    Reuters. CONFIRMED.
13. HAITI — "Haiti push to retake Carrefour". 3 Dec 02:38 UTC: Haitian police
    and army join Salvadoran soldiers to reclaim Carrefour, held by gangs
    for 3 years; ~2,500 Salvadoran troops in Haiti since late Oct.
    FIX 4 Dec: 2,500 VERIFIED by AP ("recently deployed some 2,500 troops
    to Haiti") + France 24 ("At the end of October, El Salvador sent 2,500
    military personnel to Haiti"); source upgraded DAILY SUMMARY → AP ·
    FRANCE 24. Panel body reworded so 2,500 is scoped as the total
    deployment since late Oct, not the size of the Carrefour push itself.
    FIX 4 Dec ~01:35: second sentence now "2,500 Salvadoran troops sent
    since Oct." (noun added); first sentence shortened to "Haitian forces
    join Salvadorans in push." so the body still fits 2 lines — facts
    unchanged, headline unchanged.
14. EPSTEIN — "Epstein files bill II heads to Trump's desk". Survivors could
    sue the Justice Dept. over the files law. House 419–4 · H.R. 185 ·
    Roll Call 333 (1 Dec); Senate voice vote 2 Dec; on Trump's desk.
    419–4 verified: WSJ, CNN, AP, USA Today, Jayapal house.gov, House Clerk
    Roll Call 333. "410–4" appears NOWHERE (it is a 2020 anti-lynching vote)
    — the number is printed WITH its citation, per intel §4c option (i).
    Source: WSJ · CNN. CONFIRMED.
15. ABU DHABI — "Abu Dhabi talks end with no breakthrough". Trilateral
    Russia–Ukraine–US talks (1–2 Dec) end with no breakthrough; Putin meets
    Witkoff–Kushner 5 hours in the Kremlin night of 2 Dec ("Compromises have
    not yet been found" — Ushakov); envoys on to Dublin. NO prisoner-swap
    claim (the swap quote is from the 10–11 Nov round). Source: BBC ·
    Reuters. CONFIRMED.
    FIX 4 Dec: panel body split into two sentences ("No breakthrough in
    Abu Dhabi. Separately, Putin meets Witkoff and Kushner for 5 hours.")
    — Abu Dhabi talks and the Moscow meeting are now two separate events,
    not one merged event. (Shortened to fit the panel's 2 lines — the
    longer first draft was truncated by the renderer.)

## ALSO 16–33 (all 3 Dec 2026)
16. Syria navy chief killed in Saudi exercise; 4 dead, 7 hurt — Reuters.
17. Eisenkot back on track as 6 Bennett lawmakers defect — Reuters.
18. Hasina defers return home; "any day by Dec 31" — TBS (claim, audio
    unverified per Reuters).
19. EU unveils economic security strategy — fDi Intelligence.
20. Gukesh must win Game 8; Sindarov leads 4.5–2.5 — Chess.com (Game 8,
    3 Dec 14:00 GMT, Gukesh White; Game 7 drawn in 48 moves, 2 Dec).
21. Sri Lanka flood toll rises to 465; 366 missing — DMC (3 Dec 10:00 update).
    FIX 4 Dec: PIXEL-VERIFIED 465 via 4x crop-zoom of entry.png ("rises to
    465; 366 missing" clearly legible) — evaluator "455" was a misread.
    Text unchanged.
22. M5.3 quake shakes Mackay, Queensland — GA (3 Dec 12:21 local, offshore).
    FIX 4 Dec: M5.2 → M5.3, GFZ → GA. Geoscience Australia initially 5.2,
    revised to 5.3 (event ga2026xwubpf, 12:21 AEST, depth 5 km, offshore
    near Seaforth / Lindeman & Smith islands; largest in the area in 10
    years — ABC/GA).
23. California storm eases after days of heavy rain — Yahoo (no rainfall
    figure printed — the "10.3 in" number is disputed).
24. Pope condemns West Bank church fires — Al Jazeera.
25. 122 bodies found in Cape Town police probe — day digest (swarms.news).
26. US air chaos: regulator finds fault, seeks $10.1bn — day digest.
27. UK Parliament bars smart glasses for blind MPs — day digest.
28. Tribunal rejects Argentina bid on Falklands oil — day digest.
29. Gazprom raises gas shipments to Europe — day digest.
30. Dow falls 0.2% to 51,156.87 on Thu 3 Dec, ending a seven-session winning streak (streak ran through Wed 2 Dec, close 51,257.32) — Motley Fool "Stock Market Today, Dec. 3"; AP closing data.
31. Haaland's 178th City goal passes Brook — day digest.
32. Two US soldiers killed in Jordan rollover — US ARMY (3 Dec; U.S. Army
    Central: "On 3 December, two U.S. Army soldiers died in a singular,
    non-tactical vehicle accident in Jordan." Single-vehicle rollover, NOT
    combat, under investigation, names withheld — no names printed.
    Sources: USA Today / Fox News. OPT1 5 Dec: replaces "NASA astronaut
    call closes tonight".)
33. UN: Israel likely committed war crimes in Lebanon — OHCHR (condensed from
    old panel 10: OHCHR report, reasonable grounds Israel AND Hezbollah
    committed war crimes; 3,798+ dead incl. 247+ children, 11,781 hurt,
    23,000 homes destroyed, ~300,000 displaced. OPT1 5 Dec: replaces "Day
    of Persons with Disabilities marked".)

## DATE CHECK (reframe, not just exclusion)
- Kyiv struck 2 Dec — toll counted today (24). Mauritania boat sank 1 Dec —
  toll disputed today. Epstein bill: House 1 Dec, Senate 2 Dec — lands on
  Trump's desk today. Abu Dhabi talks ended 2 Dec — envoys flew to Moscow
  today.
- NOT 3 Dec at all: Michael Caine died 1 Dec; Warren Buffett died 1 Dec;
  Nigeria bandit attack 30 Nov–1 Dec. (Per C's verified DATE CHECK.)

## Deliberately NOT printed
- "24 dead in Kyiv" / "8 dead" / "25" (Ukraine toll) — false/unverified.
- "15 years" (Kim visit) — false; correct is 44 years / since 1982.
- "November first month past 2°C" — not claimed; Copernicus 2.05°C
  attributed as a monthly anomaly.
- Clipper "success" — claimed ONLY after NASA confirmed it (OPT1 5 Dec);
  before confirmation the status was patchable, never claimed early.
- Abu Dhabi "prisoner swap agreed" — November recycling, not December.
- Kerch bridge "3 Dec" strike, Odesa ships, $1.5tn Trump budget, UN $2.8bn
  Horn appeal — unverified / single weak source (see research refresh).
