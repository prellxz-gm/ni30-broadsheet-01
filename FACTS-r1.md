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
  Clipper flyby, NASA); -11% Bitcoin to ~$52,000, lowest since Aug 2024
  (CoinDesk); $95 Brent after 5th Hormuz mine strike (Reuters).
- Timeline: OVERNIGHT Kim's train leaves Tianjin (Reuters, Wed night);
  MORNING drone hits Kyiv Oasis mall (AP); MIDDAY Nepal declares 3,915 dead
  (NDRRMA, Thu); AFTERNOON Huang testifies 15:00 UTC (USA Today live);
  EVENING Denmark signs French pact (Reuters/Élysée, 3 Dec Paris);
  TONIGHT Clipper 20:14 UTC (NASA).

## Heroes
1. MAURITANIA — "Boat toll put at 224 off Mauritania". Boat carrying 395
   capsized off Mauritania (1 Dec); Senegalese official tells the BBC 224
   feared dead, 171 survived; IOM has confirmed only 4 — toll disputed.
   Source: BBC. Badge REPORTED. (Framing "toll disputed" per rank-1 style;
   NOT excluded to DATE CHECK.)
2. KYIV — "Kyiv counts its dead: 24". 2 Dec toll = 24 across Ukraine (Kyiv 10,
   Kharkiv 6, Zaporizhzhia 4; 90+ hurt — Ukraine Interior Ministry, AP).
   NEW 3 Dec: drone hits Oasis mall, Obolon, Kyiv — 4 killed in the mall
   (+1 elsewhere in Kyiv = 5 in Kyiv 3 Dec), 23–29 hurt. NEVER "24 dead in
   Kyiv", NEVER "8 dead", NEVER "25". Source: AP. Badge CONFIRMED.
3. KIM — "Kim heads home by train". First state visit to China in 44 years
   (first since Kim Il Sung, 1982), 1–3 Dec; Tianjin tour 3 Dec, train left
   Tianjin Wed night; China MFA confirms visit "had concluded". Border
   crossing Dandong–Sinuiju NOT confirmed — not claimed. No deal announced.
   Source: Reuters · KCNA. Badge CONFIRMED.

## Small panels 4–15
4. CLIPPER — "Europa Clipper flies by Earth tonight". Closest approach
   3 Dec 20:14 UTC (~3,200 km up, west of Africa), NASA's largest spacecraft,
   gravity assist to Jupiter, arrival Apr 2030. STATUS AT BUILD (pre-flyby):
   "FLIES BY TONIGHT · 20:14 UTC" — scheduled, NOT claimed successful.
   Patch point: CLIPPER_STATUS in render.py — coordinator patches after
   04:14 WITA 4 Dec once NASA confirms. Source: NASA. Badge DUE.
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
10. UN LEBANON — "UN: war crimes in Lebanon, both sides". OHCHR report (1 Dec;
    reactions 2 Dec): reasonable grounds Israel AND Hezbollah committed war
    crimes; 3,798+ dead (incl. 247+ children), 11,781 hurt, 23,000 homes
    destroyed, ~300,000 displaced. Source: OHCHR · HRW. OFFICIAL.
    FIX 4 Dec: panel body reordered (toll first: "3,798+ dead, 23,000 homes
    lost; UN report finds reasonable grounds on both sides") so the number
    no longer sits next to "reasonable grounds" — prevents the "3,798
    reasonable" misread. Facts unchanged.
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
30. Dow rises for a 7th straight day — day digest.
31. Haaland's 178th City goal passes Brook — day digest.
32. NASA astronaut call closes tonight — day digest.
33. Day of Persons with Disabilities marked — UN (3 Dec is the annual day).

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
- Clipper "success" — not claimed before 20:14 UTC; status is patchable.
- Abu Dhabi "prisoner swap agreed" — November recycling, not December.
- Kerch bridge "3 Dec" strike, Odesa ships, $1.5tn Trump budget, UN $2.8bn
  Horn appeal — unverified / single weak source (see research refresh).
