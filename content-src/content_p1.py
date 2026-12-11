import os as _os
HERE = globals().get('HERE') or _os.path.dirname(_os.path.abspath(__file__))
# Paper 1 practice sets: verbatim extracts pulled from FRUS TEI files by span.
# Each source: label, provenance (candidate style), citation (full archival ref),
# spans (start, end) in the whitespace-normalised document text, glossary.
exec(open(HERE + '/extract.py').read())

V22 = 'frus1977-80v22'
V45 = 'frus1945v02'

def src(label, vol, n, provenance, citation, spans, gloss=None):
    return {"label": label, "provenance": provenance, "citation": citation,
            "parts": extract(vol, n, spans), "glossary": gloss or []}

SETS = {}

# ---------------------------------------------------------------- FS4A set 1
SETS["fs4a_conditions"] = {
 "title": "Germans displaced from eastern Europe, 1945",
 "iq": "What were the conditions that led to the displacement of Germans from eastern Europe in 1945?",
 "sources": [
  src("A", V45, 587,
      "A letter to the US Ambassador in London (Winant) from three London representatives of the Sudeten German Social Democratic Party, who describe themselves as freely elected members of the pre-war Czechoslovak parliament, 7 June 1945.",
      "Foreign Relations of the United States (FRUS), 1945, vol. II, doc. 587 (State Department file 740.00119 EAC/6–2045).",
      [("We take the liberty of drawing", "indiscriminate retribution."),
       ("The fate of millions of members", "guilty and innocent alike."),
       ("While we ourselves are deprived", "minority populations of Czechoslovakia.")]),
  src("B", V45, 615,
      "A telegram from the US Ambassador in Czechoslovakia (Steinhardt) to the US Secretary of State, Prague, 20 September 1945, reporting what the Czechoslovak authorities told the embassy.",
      "FRUS, 1945, vol. II, doc. 615 (telegram 368, file 840.4016/9–2045).",
      [("There are two groups of Germans", "expelled under Potsdam Agreement."),
       ("As large number of Czechs and Slovaks", "cannot agree to further delay."),
       ("They also point out that a large Russian army", "expelled from Czechoslovakia.")],
      ["Potsdam Agreement: the agreement of the USA, UK and USSR at the Potsdam Conference (summer 1945)."]),
  src("C", V45, 647,
      "A despatch from the United States Political Adviser for Germany (Murphy) to the US Secretary of State, Berlin, 23 November 1945, sending the Allied plan for transferring German populations into occupied Germany.",
      "FRUS, 1945, vol. II, doc. 647 (despatch 1368, file 840.4016/11–2345).",
      [("The second phase of the resettlement of German populations", "the remaining 6 per cent from various places in Germany.")],
      ["Reichsdeutsche and Volksdeutsche (used earlier in the document): German citizens, and ethnic Germans living outside Germany."]),
 ],
 "key": {
  "q1": ["A: 'wholesale expropriation and expulsion' of German and Hungarian minorities; an 'administrative and military campaign of indiscriminate retribution' → state policy of retribution by the new Czechoslovak government as a condition.",
         "A: 'retribution ... to guilty and innocent alike', even loyalist anti-Nazi Social Democrats; no minority protection in Allied 'transitory measures' → persecution and fear of reprisals, plus an Allied failure to protect.",
         "B: about 1,000,000 Germans who had fled 'before advancing Soviet armies' → combat operations and Allied (Soviet) victory as a condition.",
         "B: 2,500,000 Sudeten Germans, about 1,500,000 'to be expelled under Potsdam Agreement' → Allied agreement gave legal cover; expulsion was official policy.",
         "B: returning Czechs and Slovaks 'without houses or means of earning a livelihood'; food burden, Russian army consuming food → economic factors (housing, food) drove the demand to expel quickly.",
         "Connection: A presents expulsion as retribution; B presents it as an administrative and economic necessity under Potsdam. Both agree the Czechoslovak state drove it."],
  "q2": ["Author: Murphy, US Political Adviser in Berlin, reporting an Allied Control Authority plan → an official, planning view focused on numbers and logistics, useful for scale (6,650,000 to be transferred; about 5,000,000 already gone from the Polish-administered areas).",
         "Purpose: to inform Washington of the transfer programme and its burden on the zones → emphasises orderly administration and capacity, not the experience or causes of flight.",
         "Access: figures come from the Berlin city office for expelled persons and Allied estimates ('exact data are not available') → useful for approximate scale and origins (East Prussia, Silesia etc.), limited in precision.",
         "Date and place: November 1945, Berlin, after the Potsdam decision and before the main organised transfers → shows that much flight had happened before the plan (500,000 a month into Berlin in Aug–Sept), so it helps separate wartime flight from planned expulsion.",
         "Limit: says nothing about why individuals left (fear, violence, retribution) — the condition A stresses; it is from the Allied side that agreed the transfers."],
  "q3": ["A: perspective of exiled anti-Nazi Sudeten German politicians → displacement as indiscriminate ethnic retribution by Prague, enabled by Allied neglect; seeking Allied protection (purpose shapes tone).",
         "B: Czechoslovak government perspective, relayed by the US ambassador → expulsion as lawful (Potsdam), necessary for housing, food and political stability; frustration with Allied delay.",
         "C: Allied occupation administration perspective → displacement as a population-transfer problem of numbers and zones; also shows flight from the east before any plan.",
         "Similarity: B and C both treat the transfers as an agreed Allied policy; A and B agree the Czechoslovak state was the driving force.",
         "Difference: A stresses persecution and injustice; B stresses economic and political necessity; C stresses scale and logistics.",
         "Together they show several conditions: Soviet military advance, Allied agreement at Potsdam, retribution/persecution, and economic pressures; none gives the voice of the expelled individuals themselves."]
 }
}

# ---------------------------------------------------------------- FS4A set 2
SETS["fs4a_response"] = {
 "title": "The Allies and displaced persons in Germany, 1945",
 "iq": "What shaped the Allied response to displaced persons in Germany in 1945?",
 "sources": [
  src("A", V45, 68,
      "A memorandum by the Soviet delegation to the Council of Foreign Ministers, London, 13 September 1945.",
      "FRUS, 1945, vol. II, doc. 68 (C.F.M.(45) 10; Council of Foreign Ministers Files, Lot M–88).",
      [("Furthermore, the Soviet Government consider it necessary", "connected with their repatriation."),
       ("4. The anti-Soviet activities conducted", "return to the Soviet Union.”")]),
  src("B", V45, 543,
      "An aide-mémoire from the British Chargé d'Affaires in Washington (Balfour) to the US Acting Secretary of State, Washington, 4 August 1945, on Polish displaced persons in Germany.",
      "FRUS, 1945, vol. II, doc. 543 (file 800.4016 DP/8–445).",
      [("His Majesty’s Government have so far been at pains", "made their way back from Poland."),
       ("In this connexion it seems important from the political standpoint", "British and United States authorities."),
       ("that the two Governments should resist all attempts", "services provided by U.N.R.R.A.")],
      ["Polish Provisional Government: the new government in Warsaw recognised by the USA and UK in July 1945.",
       "U.N.R.R.A.: United Nations Relief and Rehabilitation Administration."]),
  src("C", V45, 570,
      "A letter from the US Secretary of War (Patterson) to the US Acting Secretary of State (Acheson), Washington, 19 December 1945.",
      "FRUS, 1945, vol. II, doc. 570 (file 840.48 Refugees/12–1945).",
      [("General McNarney reports that an estimated 300 persons per day", "only accessible safehaven remaining in Europe."),
       ("If no progress is made in resettlement activities", "rather than reducing it."),
       ("As a result of the insistence of this Government, UNRRA was prohibited", "displaced persons in Germany.")],
      ["General McNarney: US commander in Germany. Military Government Law 161 (in the letter) prohibited entry into the US zone."]),
 ],
 "key": {
  "q1": ["A: Soviet demand for 'unhindered access' to camps holding Baltic, western Ukrainian and Byelorussian people it calls 'Soviet nationals' → the response was shaped by a dispute over who counted as a Soviet citizen and by the Yalta repatriation agreements.",
         "A: complaint about 'anti-Soviet activities' and 'intimidation' in camps → the USSR saw refusal to return as manipulation; repatriation was politicised.",
         "B: Britain avoids forcing Poles to make 'an immediate final decision'; some repatriated Poles had already come back → Western policy shaped by reluctance to force return and by doubts about conditions in Poland.",
         "B: wish that returning DPs carry 'favourable recollections' and to keep the issue out of the Allied Control Commission to avoid 'Soviet intervention' → Cold War suspicion and political image shaped the response.",
         "Connection: A and B are two sides of the same dispute: the USSR wants rapid return and access; Britain wants voluntary, delayed return."],
  "q2": ["Author: US Secretary of War, responsible for the Army that ran the US zone → focuses on the Army's practical burden (care, supplies, staff losses through demobilisation).",
         "Purpose: to push the State Department into a 'firm policy decision' and a civilian agency → may stress problems and urgency to shift responsibility away from the Army.",
         "Date: December 1945, months after the summer repatriations, when Polish Jews were entering the zone (300 a day into Bavaria) → shows a new phase: post-war flight of persecutees, not wartime DPs.",
         "Evidence: relies on McNarney's cable and admits the potential numbers 'cannot be determined accurately' → useful for the US government's perception, weaker as a count.",
         "Context of UNRRA limits: US insistence that UNRRA not supply basic needs, and some UNRRA members opposing help for those refusing return → shows organisational and political constraints on the response.",
         "Limit: internal US view; nothing from DPs or from the Soviet side."],
  "q3": ["A: Soviet government → repatriation as a right under agreements; non-return blamed on fascist/émigré pressure; response should be faster and allow Soviet access.",
         "B: British government → voluntary, orderly return; distrust of Soviet influence; concern for Britain's and America's image in Poland.",
         "C: US War Department → practical burden, new Jewish refugees, no policy on asylum, need for resettlement and a civilian agency.",
         "Similarity: B and C both point toward people who would not or could not return (non-repatriables), and the need for planning beyond repatriation.",
         "Difference: A treats non-return as illegitimate and engineered; B and C treat it as a real problem requiring choice or asylum.",
         "Overall: the response was shaped by wartime agreements, emerging East–West suspicion, practical capacity and the limits placed on UNRRA."]
 }
}

# ---------------------------------------------------------------- FS4B set 1
SETS["fs4b_why_boat"] = {
 "title": "Why people left Vietnam by boat, 1979–1980",
 "iq": "Why did people leave Vietnam by boat in 1979–1980?",
 "sources": [
  src("A", V22, 46,
      "A telegram from the US Embassy in Bangkok to the US State Department, 21 February 1979, reporting interviews with newly arrived Vietnamese refugees at Songkhla camp, southern Thailand, on 13–15 February 1979.",
      "FRUS, 1977–1980, vol. XXII, doc. 46 (telegram 5698; CIA, Executive Registry Subject Files).",
      [("Vietnamese refugees arriving in Thailand in February described to us", "he added."),
       ("“Socialist transformation,” floods, corruption", "These are common themes in the refugees’ stories."),
       ("Despite the doubling or worse of prices", "have not changed."),
       ("Farmland was all collectivized early in 1978.", "Farmland was all collectivized early in 1978.")],
      ["Kampuchea: Cambodia. Vietnam invaded it in December 1978."]),
  src("B", V22, 148,
      "A report by the US consul at Songkhla, southern Thailand, on the motivations of Vietnamese boat refugees, sent by the US Embassy in Bangkok to the State Department on 30 December 1980.",
      "FRUS, 1977–1980, vol. XXII, doc. 148 (telegram 61499, part B; National Archives, RG 59).",
      [("Those among recent arrivals affiliated", "at most twenty percent."),
       ("Under such circumstances it should not be surprising", "in the United States."),
       ("The most important of these is the almost certain knowledge", "resettled in the United States.")]),
  src("C", V22, 148,
      "A comment by the refugee section of the US Embassy in Bangkok, attached to the same telegram of 30 December 1980 to give a different view from the consul's report (Source B).",
      "FRUS, 1977–1980, vol. XXII, doc. 148 (telegram 61499, part C).",
      [("Boat refugees are leaving Vietnam for a variety of reasons.", "victims of the political policies of the SRV."),
       ("Without doubt the U.S. and third country resettlement programs", "drive many Vietnamese on to refugee boats.")],
      ["SRV: Socialist Republic of Vietnam."]),
 ],
 "key": {
  "q1": ["A: despair at Hanoi's war in Kampuchea and distrust of government ('lies to them') → political alienation as a push factor.",
         "A: 'Socialist transformation', floods, corruption, war → economic collapse; inflation 'threat to survival'; prices doubled but salaries unchanged → economic push factors.",
         "A: farmland collectivised early in 1978 → policy-driven economic change behind departure.",
         "B: political refugees (former regime, re-education camps, new economic zones) are 'at most twenty percent' → persecution was real but, by late 1980, a minority motive in the consul's view.",
         "B: 'at least one-half' left for a 'better economic life' in the US; near-certain resettlement → pull factors and economic aims.",
         "Connection: A and B both stress economic hardship, but A frames it as a result of government policy (push), B as a search for prosperity (pull)."],
  "q2": ["Author: the embassy's refugee section, the office that processes refugees for the US programme → close, long-term contact with case files; also an interest in defending the programme.",
         "Purpose: written to answer the Songkhla report and to argue that resettlement is needed 'to preserve temporary asylum' → it stresses push factors and the political character of the flow.",
         "Evidence: uses statistics only for refugees accepted by the US programme (75% professionals, middle class, students, officials) → useful for that caseload, not for all boat refugees, so may over-represent political cases.",
         "Date: December 1980, after the 1979 crisis and Geneva → reflects debate over whether later departures were refugees or migrants; useful for the IQ's later period.",
         "Limit: a US official view; no direct refugee voices; written inside a policy argument (push vs pull)."],
  "q3": ["A: refugees' accounts reported by US officials (Feb 1979) → push: war, distrust, economic collapse from state policy.",
         "B: US consul at Songkhla (Dec 1980) → mostly pull: economic betterment and certainty of US resettlement; persecution a minority.",
         "C: US embassy refugee section (Dec 1980) → mostly push: whole groups 'defined out' of the communist system; people would flee even without resettlement.",
         "Similarity: all three accept economic hardship and some political persecution; B and C agree resettlement programmes have a 'magnetic effect'.",
         "Difference: B and C, from the same embassy and date, disagree on weighting push and pull; A predates both and is closer to the refugees' own words.",
         "Judgement: together they show mixed motives; best answers weigh who is speaking and why (programme defence vs scepticism)."]
 }
}

# ---------------------------------------------------------------- FS4B set 2
SETS["fs4b_us_response"] = {
 "title": "The US response to Indochinese refugees, 1977–1978",
 "iq": "Why did the United States expand its response to Indochinese refugees in 1977–1978?",
 "sources": [
  src("A", V22, 110,
      "A memorandum from the US Secretary of State (Vance) to President Carter, Washington, 23 June 1977.",
      "FRUS, 1977–1980, vol. XXII, doc. 110 (Carter Library).",
      [("Many Indochinese refugees who are escaping by sea are drowning", "reach their shores."),
       ("I believe the United States bears a special responsibility", "tragic loss of life and suffering."),
       ("In my view, both the past American role in Indochina", "take immediate action.")]),
  src("B", V22, 126,
      "A telegram from the US Embassy in Bangkok to the State Department and to the US Vice President's party in Manila, 3 May 1978.",
      "FRUS, 1977–1980, vol. XXII, doc. 126 (telegram 12853; Carter Library, Mondale Papers).",
      [("Despite the impending boat refugee crisis", "inland camps."),
       ("There is a final proposal which would have the greatest immediate importance", "politically on the Thai and other governments.")],
      ["RTG: Royal Thai Government. Kriangsak: Thai Prime Minister. USG: United States Government."]),
  src("C", V22, 33,
      "A US record of a conversation in New York, 30 November 1978, between a US State Department official (Oakley) and a Vietnamese official (Co), during talks on normalising US–Vietnamese relations.",
      "FRUS, 1977–1980, vol. XXII, doc. 33 (Department of State, Lot 94D430).",
      [("The United States itself is of course a nation of immigrants", "95 percent of the Vietnamese refugees have found work."),
       ("But, the present situation, with well over 10,000 persons per month", "following World War II in Europe."),
       ("We would hope that a means could be found", "very bad effect on Vietnam’s international image.")],
      ["UNHCR: UN High Commissioner for Refugees."]),
 ],
 "key": {
  "q1": ["A: refugees drowning because ships refuse to pick them up when no country guarantees acceptance → humanitarian crisis at sea as a reason.",
         "A: the 'logjam on resettlement' stops Asian countries granting temporary asylum → the US must resettle to keep first asylum open (strategic-humanitarian logic).",
         "A: 'special responsibility', 'basic human rights', 'past American role in Indochina' → moral obligation and Carter's human-rights policy.",
         "B: over 100,000 in UNHCR camps in Thailand, forcible repatriations to Laos, pressure on Kriangsak → fear that Thailand would close its border.",
         "B: a balanced US intake of boat and land cases and a US transit centre would keep first-asylum countries 'hospitable' → expansion as a tool to influence regional governments.",
         "Connection: A and B share the reasoning that US resettlement keeps asylum open in Southeast Asia."],
  "q2": ["Context: a diplomatic conversation during normalisation talks, recorded by the US side → the refugee issue is used as leverage and appears beside Cambodia, China and the Soviet treaty.",
         "Purpose: to press Hanoi to 'organise' departures and stop bribes, presenting the US as a generous 'nation of immigrants' → self-image and persuasion shape the content.",
         "Date: November 1978, as departures exceeded 10,000 a month and before the December UNHCR meeting → shows US concern growing as numbers rose.",
         "Audience: a Vietnamese official → the speaker avoids blaming the central government directly ('we do not have proof'), so the source understates US accusations.",
         "Useful for: why the US wanted an orderly-departure approach and how domestic politics (Congress, Bell's testimony) mattered; limited as evidence of Vietnamese views (Co's reply on refugees is not given)."],
  "q3": ["A: Secretary of State to the President → moral responsibility and human rights; resettlement to unlock first asylum.",
         "B: US embassy in Thailand → regional politics: keeping Thailand and Malaysia willing; practical processing.",
         "C: US diplomat to Vietnam → pressure on Hanoi; US generosity as image; refugees as a problem of organisation and international reputation.",
         "Similarity: all three present the crisis as beyond what neighbours can absorb and look for US action to stabilise the region.",
         "Difference: A stresses moral duty; B stresses influence over host governments; C shifts responsibility to Vietnam.",
         "All are US government sources: none shows refugee or Southeast Asian governments' own words; this limits the IQ's answer to official US reasoning."]
 }
}

# ---------------------------------------------------------------- W17
SETS["w17_cambodia_response"] = {
 "title": "Responding to Cambodians in Thailand, 1979",
 "iq": "What was the response to Cambodians who fled to Thailand in 1979?",
 "sources": [
  src("A", V22, 71,
      "A report by Rosalynn Carter, wife of the US President, on her visit to refugee camps in Thailand on 8–10 November 1979, prepared in the Office of the First Lady, Washington (undated).",
      "FRUS, 1977–1980, vol. XXII, doc. 71 (Carter Library).",
      [("At the refugee camps in Thailand, I witnessed", "I shall never forget them."),
       ("The Thai government is dealing with the massive influx", "We must give Thailand our support and understanding."),
       ("The relief efforts of international agencies", "limited financial and human resources.")]),
  src("B", V22, 181,
      "A letter from the Prime Minister of Thailand, General Kriangsak Chomanan, to US President Carter, Bangkok, 7 December 1979.",
      "FRUS, 1977–1980, vol. XXII, doc. 181 (Carter Library).",
      [("We are greatly encouraged when we learn", "lessen the financial burden of Thailand."),
       ("As you are aware, the root cause of the Kampuchean refugees", "change the course of policy.")],
      ["Kampuchea: Cambodia."]),
  src("C", V22, 144,
      "A joint statement by the Foreign Ministers of the Association of Southeast Asian Nations (ASEAN), Kuala Lumpur, 14 December 1979, as sent to Washington by the US Embassy in Malaysia.",
      "FRUS, 1977–1980, vol. XXII, doc. 144 (telegram 16956; Carter Library, Mondale Papers).",
      [("The continued fighting along and near the Thai/Kampuchean border", "Southeast Asian region as a whole."),
       ("The Foreign Ministers emphasized that they have always had reservations", "solution to the Kampuchean problem.")],
      ["Democratic Kampuchea: the Khmer Rouge government overthrown by Vietnam's invasion. ASEAN in 1979: Indonesia, Malaysia, the Philippines, Singapore, Thailand."]),
 ],
 "key": {
  "q1": ["A: starvation, disease, separated children in Thai holding centres (Sakeo) → scale of need that the response faced.",
         "A: Thailand 'opened their borders' and set up holding centres away from the fighting → Thai national response of temporary asylum.",
         "A: risks for Kriangsak; need for 'visible ... support' and better coordination of agencies → the response depended on international backing.",
         "B: the US decision to expedite relief and increase resettlement; rising contributions 'to lessen the financial burden' → international response through aid and resettlement.",
         "B: 'root cause' is Vietnam's 'war of aggression'; calls for political, diplomatic and economic pressure on Vietnam → the response was also political, not only humanitarian.",
         "Connection: A and B agree that Thailand carried a heavy burden and needed US support."],
  "q2": ["Origin: ASEAN foreign ministers (regional bloc including Thailand) → a collective regional government perspective.",
         "Purpose: a public diplomatic statement to build pressure for Vietnamese withdrawal and support Thailand → frames refugees as a security threat and a result of 'foreign forces'.",
         "Date: December 1979, after UN General Assembly resolution 34/22 and while 600,000 were reported 'poised along the border' → useful for how the region saw the scale and security risk.",
         "Recognition of Democratic Kampuchea despite 'reservations about Pol Pot' → shows political priorities (opposing Vietnam's intervention) shaped the response more than humanitarian ones.",
         "Limits: diplomatic language; reached Washington via the Malaysian foreign ministry and US embassy; no detail on relief on the ground."],
  "q3": ["A: US First Lady after a visit → humanitarian: suffering, children, praise for Thailand, urgent aid.",
         "B: Thai Prime Minister → gratitude and appeal: burden on Thailand, Vietnam as root cause, wants pressure and economic help.",
         "C: ASEAN ministers → regional security: border threat, UN observers, political solution, recognition of Democratic Kampuchea.",
         "Similarity: B and C share the political framing (Vietnam's intervention, need for a political solution); A and B share the humanitarian burden on Thailand.",
         "Difference: A is mainly humanitarian; C barely mentions relief; B mixes both and adds economic requests.",
         "Overall: the response combined humanitarian aid, temporary asylum and Cold War diplomacy; none of the sources gives the refugees' own voices."]
 }
}

# ---------------------------------------------------------------- W18
SETS["w18_laos_hmong"] = {
 "title": "Laos and the Hmong, 1978–1979",
 "iq": "How was displacement from Laos experienced by the Hmong and other refugees in 1978–1979?",
 "sources": [
  src("A", V22, 30,
      "A telegram from the US Embassy in Vientiane to the State Department, 3 November 1978, reporting a meeting on 30 October 1978 between US Assistant Secretary of State Holbrooke and the Lao Acting Foreign Minister, Khamphay Boupha.",
      "FRUS, 1977–1980, vol. XXII, doc. 30 (telegram 1144; Department of State, Lot 94D430).",
      [("Khamphay explained that all Lao were attending political seminars", "trained and armed by the U.S. in the past."),
       ("Holbrooke expressed concern about shooting at people", "normal police activity such as that which took place in the U.S.")],
      ["Meo: an older name for the Hmong. RLG: Royal Lao Government (before 1975). LPDR: Lao People's Democratic Republic."]),
  src("B", V22, 165,
      "A telegram from the US Embassy in Bangkok to the State Department, 25 April 1978, prepared for the US Vice President's visit to Thailand.",
      "FRUS, 1977–1980, vol. XXII, doc. 165 (telegram 12048; Carter Library, Mondale Papers).",
      [("RTG approach to land case refugees has always been more ambiguous.", "despite initial negative attitudes of some local officials.")],
      ["RTG: Royal Thai Government. Mekong: the river forming much of the Thai–Lao border. Phu Bia: a mountain area in Laos."]),
  src("C", V22, 58,
      "A telegram from the US chargé d'affaires in Vientiane to Assistant Secretary of State Holbrooke, 4 September 1979, written as his posting in Laos ended.",
      "FRUS, 1977–1980, vol. XXII, doc. 58 (telegram 640; Carter Library).",
      [("The human rights problem is a serious one.", "interferes with broader policy aims.")],
      ["LPDR: Lao People's Democratic Republic."]),
 ],
 "key": {
  "q1": ["A: Lao minister says the Meo (Hmong) were offered 'a better life in the lowlands' but 'took up arms' and some had been armed by the US → the Lao government frames Hmong displacement as counter-insurgency against former US allies.",
         "A: 'political seminars' for former RLG officials → re-education as an experience the US raised (fear of reprisals).",
         "A: shooting at people crossing the Mekong; leavers called 'criminals and outlaws' → flight was illegal and dangerous; refugees risked being shot.",
         "B: Thai local officials forcibly repatriated groups, or used 'coercive measures forcing refugees across Mekong' → arrival in Thailand was uncertain and refugees could be pushed back.",
         "B: Hmong 'fleeing from Vietnamese/Lao troops in Phu Bia' allowed into Nongkhai → Hmong fled military operations; reception varied by province.",
         "Connection: A and B together show danger at both ends of the crossing."],
  "q2": ["Author and timing: the outgoing US chargé in Vientiane (Sept 1979), writing privately to Holbrooke as he leaves → candid, policy-focused advice.",
         "Purpose: to argue for a policy of 'differentiation' (better treatment of Laos than Vietnam) → he plays down the Hmong 'genocide' charge because it 'interferes with broader policy aims'.",
         "Access: based in Vientiane with contact with Lao leaders, not with Hmong in the hills or camps → limited evidence of Hmong experience.",
         "Context: the 'Hmong gas issue' was being raised with the Lao → the source confirms a US concern about chemical attacks while denying genocidal intent.",
         "Use: shows how US officials judged the campaign against the Hmong ('not particularly nice—no war is'); must be weighed against Hmong testimony absent from these sources."],
  "q3": ["A: Lao government (via a US record) → Hmong as armed rebels and former US clients; leavers as criminals; re-education as normal 'seminars'.",
         "B: US embassy in Thailand → refugees' insecure reception: forcible return, coercion, but some Hmong admitted.",
         "C: US chargé in Laos → campaign against 'dissident Hmong' is war, not genocide; human-rights case should be made carefully for policy reasons.",
         "Similarity: A and C both see a military campaign against armed Hmong (though C criticises it); B and C both come from US officials balancing policy with humanitarian concern.",
         "Difference: A denies wrongdoing; C admits harsh conduct and 'gas issue'; B shows another government (Thailand) adding to the experience of displacement.",
         "No source gives Hmong voices; strong answers note this gap when judging how displacement was experienced."]
 }
}

# ---------------------------------------------------------------- W19
SETS["w19_cambodia_why"] = {
 "title": "Why Cambodians fled to the Thai border, 1979–1980",
 "iq": "Why did so many Cambodians flee to the Thai border in 1979–1980?",
 "sources": [
  src("A", V22, 56,
      "An intelligence assessment by the US Central Intelligence Agency (CIA), 'Kampuchea: Famine, Fighting, and Refugees' (NI 79-10007), September 1979, key judgments.",
      "FRUS, 1977–1980, vol. XXII, doc. 56 (CIA, Office of the DCI).",
      [("We estimate that the Kampuchean population has been reduced", "severely reduced."),
       ("The estimated numbers of persons facing starvation", "near towns and cities."),
       ("Many factors will influence the refugee flow", "try to cross into Thailand."),
       ("The fighting will intensify in the dry season", "little prospect for a negotiated peace at present.")]),
  src("B", V22, 178,
      "A letter from the Prime Minister of Thailand, General Kriangsak Chomanan, to US President Carter, Bangkok, 31 October 1979.",
      "FRUS, 1977–1980, vol. XXII, doc. 178 (Carter Library).",
      [("The plights of the Kampuchean refugees are beyond anything humanly imaginable.", "beyond anything humanly imaginable."),
       ("It is altogether clear that the entire Khmer race", "nothing is done in time to alleviate their situation."),
       ("There can be no light at the end of the tunnel", "direct result of the ongoing armed conflict in that country.")]),
  src("C", V22, 86,
      "A US record of a meeting in Washington, 27 February 1980, between the US Secretary of State (Vance) and Prince Norodom Sihanouk, who called himself the 'traditional leader' of Cambodia.",
      "FRUS, 1977–1980, vol. XXII, doc. 86 (Washington National Records Center, RG 330).",
      [("Since my liberation in January 1979", "colonized by Vietnam."),
       ("I request that the rich countries of the west", "free and independent Cambodia.")]),
 ],
 "key": {
  "q1": ["A: population fell from over 7 million to about 5.8 million; farmland 'severely reduced' → long-term destruction (Khmer Rouge years and war) underlay the crisis.",
         "A: 2.25–3.5 million facing starvation; if famine spreads, 'tens of thousands each month' may cross → famine as the main driver.",
         "A: fighting to intensify in the dry season; no negotiated peace → conflict and insecurity as a second driver.",
         "B: exodus 'caused by widespread famine and starvation', 'a direct result of the ongoing armed conflict' → agrees with A on famine, but blames Vietnam's 'armed intervention'.",
         "B: 'entire Khmer race ... danger of extinction' → emphasises scale and urgency (purpose: an appeal).",
         "Connection: both name famine and fighting; A is cautious and conditional, B assigns blame."],
  "q2": ["Speaker: Sihanouk, a Cambodian royal leader who lived under the Khmer Rouge for over three years and is seeking a political role → claims insider knowledge, but has political aims.",
         "Audience and purpose: the US Secretary of State; Sihanouk wants Western support and acceptance of more refugees → frames flight as a search for 'freedom and dignity' and attacks 'Vietnamese colonialism'.",
         "Date: February 1980, after Vietnam's invasion and the 1979 famine → his account links two phases (Khmer Rouge rule, then Vietnamese occupation).",
         "Nature of record: a US memorandum of conversation, drafted by a US official → a summary of his words, not his own text.",
         "Use: valuable for a Cambodian nationalist perspective on political causes; limited on famine and on the experiences of ordinary refugees."],
  "q3": ["A: CIA analysts → famine, fighting and population loss; neutral, estimate-based, focused on numbers.",
         "B: Thai Prime Minister → famine caused by Vietnam's intervention; danger to Thailand and region; appeal for support.",
         "C: Sihanouk → political oppression under the Khmer Rouge, then humiliation under Vietnam; asks the West to resettle refugees.",
         "Similarity: B and C both blame Vietnam; A and B both stress famine and conflict.",
         "Difference: A does not assign blame; C barely mentions famine and stresses freedom and dignity; B links the crisis to Thai security.",
         "Strong answers judge which perspective best explains the 1979–1980 movement and note none is a refugee's own account."]
 }
}

if __name__ == '__main__':
    import json
    json.dump(SETS, open(HERE + '/p1_sets.json', 'w'), ensure_ascii=False, indent=1)
    for k, s in SETS.items():
        print(k, [len(' … '.join(x['parts']).split()) for x in s['sources']])
