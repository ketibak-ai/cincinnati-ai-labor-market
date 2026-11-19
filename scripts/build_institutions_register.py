"""H20-H22 (version 3.0): school districts, public institutions and hospital systems.

Coded by hand from web searches on 19 November 2026 (each "none found" = nothing on the
district's or government's own policy pages that a search surfaced, and nothing in two web
searches). Sources are listed per row. Grades for H22 follow the agent register: 1 = the
organization's own record, 2 = a named executive in the press, 3 = vendor or unnamed report
(not counted).

Outputs: data/h20_school_ai_policies.csv, data/h21_public_institutions_ai.csv,
         data/h22_hospital_ai.csv, output/h20_h22_trace.txt
"""
import os

import pandas as pd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
P = lambda *a: os.path.join(ROOT, *a)
ENQ = "https://www.yahoo.com/news/articles/ohio-schools-must-ai-policies-051536415.html"

# leaid -> (code, how established, detail, source)
H20 = {
    "3904375": ("policy found", "policy text seen", "Policy 7540.07, adopted 23 Sept 2024; written in-house by an AI task force",
                "https://go.boarddocs.com/oh/cps/Board.nsf/files/D96M4Q596333/$file/5a%20RES%20Adopting%20Policy%207540.07%2009-23-2024.pdf"),
    "2100510": ("none found", "", "Kentucky does not require a policy", ""),
    "3904611": ("policy found", "policy text seen", "Policy 7540.09, adopted 9 Jan 2025 (Neola)", "https://go.neola.com/lakota-oh/policy/policy-manual/po7540.09"),
    "2103090": ("none found", "", "Kentucky does not require a policy", ""),
    "3905045": ("guidance only", "news report", "Generative AI educator guidelines (2023-24) and an approved-tools list (Sept 2025); "
                "first reading of a board AI policy in May 2026, adoption not confirmed",
                "https://citizenportal.ai/articles/11288648/Ohio/School-Districts/Mason-City/Mason-City-Schools-begins-first-reading-of-required-AI-policy-board-to-review-in-June"),
    "3904610": ("none found", "", "Not formalized as of 13 Jan 2026 (Enquirer); nothing later found", ENQ),
    "3904410": ("policy found", "news report", "Reported finalized (Neola) as of 13 Jan 2026; text not read", ENQ),
    "3904736": ("none found", "", "Not formalized as of 13 Jan 2026 (Enquirer); nothing later found", ENQ),
    "3904635": ("none found", "", "First reading (14 Jan 2026) of a narrower policy on recording and AI processing of communications; "
                "no general AI policy found",
                "https://citizenportal.ai/articles/10531898/Ohio/School-Districts/West-Clermont-Local/Board-hears-first-reading-of-multiple-policy-updates-including-AIrecording-rules"),
    "3904737": ("guidance only", "district page", "Parent-facing AI guidance page; no board policy found", "https://www.ohlsd.us/parent-resources/ai-guidance-36"),
    "3904734": ("policy found", "news report", "Reported to have approved a separate AI policy as of 13 Jan 2026; text not read", ENQ),
    "3905042": ("none found", "", "", ""),
    "3904550": ("policy found", "policy text seen", "Policy 2291 (EHAG) Use of Generative AI, posted July 2026",
                "https://www.milfordk12.org/apps/pages/2291"),
    "3904440": ("none found", "", "", ""),
    "3904467": ("policy found", "news report", "Reported to have approved a separate AI policy as of 13 Jan 2026; text not read", ENQ),
    "3904486": ("policy found", "policy text seen", "Policy 7540.09, adoption date shown 24 June 2026 (Neola); reported finalized in Jan 2026",
                "https://go.neola.com/sycamore-oh/policy/policy-manual/po7540.09"),
    "3905044": ("none found", "", "", ""),
    "3904421": ("policy found", "news report", "Meeting summaries: first reading May 2026, adopted 15 June 2026",
                "https://app.govly.com/public/meetings/33346"),
    "2100900": ("none found", "", "Kentucky does not require a policy", ""),
}

H21 = [
    ("City of Cincinnati", "city", "none found",
     "yes: 'MidWest Con - AI Investment' $50,000 (FY2026-27 budget); 'Plans Examination Artificial Intelligence Enhancement' $300,000 capital (FY2027 update)",
     "A regional AI task force asked the city for $200,000 for pilots and presented a draft policy (May 2026); "
     "council said it would review other cities' policies. The city proclaimed 8 June 2026 Cincy AI Day.",
     "https://citizenportal.ai/articles/8010534/ohio/hamilton-county/cincinnati/cincinnati-city-council/ai-task-force-urges-cincinnati-to-adopt-ai-policy-pilots-and-a-local-ai-lab-requests-200000-to-start"),
    ("Hamilton County (OH)", "county", "none found", "none found",
     "The county's 911 centre put a plan to route non-emergency calls to an AI answering system on hold after the call-takers' "
     "union objected (2026). The 2026 budget summaries mention no AI item.",
     "https://www.wcpo.com/news/local-news/hamilton-county-emergency-communications-centers-proposed-ai-system-on-hold-after-union-pushback"),
    ("Butler County (OH)", "county", "none found", "none found", "", ""),
    ("Warren County (OH)", "county", "none found", "none found", "", ""),
    ("Clermont County (OH)", "county", "none found", "none found", "", ""),
    ("Boone County (KY)", "county", "none found", "none found", "", ""),
    ("Kenton County (KY)", "county", "none found", "none found", "", ""),
    ("Campbell County (KY)", "county", "none found", "none found", "A general computer-use policy for county staff does not mention AI.",
     "https://codelibrary.amlegal.com/codes/campbellcounty_ky/latest/campbellcounty_ky/0-0-0-902"),
    ("Hamilton County Court of Common Pleas", "court", "court rule", "",
     "Local Rule 49: anyone filing must disclose AI help in a signed certification, stays responsible for accuracy, and can be "
     "sanctioned for breaches. In the local rules book effective 9 Oct 2025.",
     "https://hamiltoncountycourts.org/wp-content/uploads/2024/07/Local-Rule-49-AI.pdf"),
]
H21_CONTEXT = [
    ("City of Covington (KY)", "AI Governance and Use Policy, No. 503, passed 28 Oct 2025", "https://linknky.com/wp-content/uploads/2025/10/Covington-AI-policy.pdf"),
    ("Clermont County Municipal Court", "Local Rule 62 on AI in court submissions",
     "https://municipal.clermontcountyohio.gov/media/LocalRules/Local-Rule-62-Use-of-Artificial-Intelligence-in-Court-Submissions.pdf"),
    ("Campbell Family Court, Division III (KY)", "Rule 11 on AI, 6 Mar 2026: AI-drafted language must be checked by a person",
     "https://legalaigovernance.com/tracker/court-orders/ky-campbell-family-div3-rule-11-ai/"),
    ("Hamilton County Juvenile Court", "Local Rule 10 on AI", "https://juvenile-court.org/wp-content/uploads/2026/01/final-local-rules-with-tabs-011426.pdf"),
]

# system, use, patient-facing?, stage, grade, source
H22 = [
    ("Bon Secours Mercy Health", "Ambient documentation of visits, physicians first, now nurses (Dragon Copilot)", True, "in use", 2,
     "https://www.beckershospitalreview.com/innovation/bon-secours-mercy-healths-next-digital-ventures-move.html"),
    ("Bon Secours Mercy Health", "'Catherine' AI digital assistant for orthopedic patients, Cincinnati (Dec 2024)", True, "in use", 1,
     "https://admin.mercy.com/news-events/news/cincinnati/2024/mercy-health-cincinnati-first-to-launch-ai-powered-digital-assistant"),
    ("The Christ Hospital Health Network", "Epic AI lung-nodule detection; sixfold more nodules tracked", True, "in use", 2,
     "https://www.beckershospitalreview.com/healthcare-information-technology/ai/lets-make-our-physicians-superhuman-how-christ-hospital-uses-ai-in-epic/"),
    ("The Christ Hospital Health Network", "AI-drafted replies to patient messages (Epic and Microsoft)", True, "pilot", 3,
     "https://news.yahoo.com/cincinnati-hospitals-artificial-intelligence-chatgpt-030509336.html"),
    ("TriHealth", "Virtual nursing and AI cancer detection in hospital rooms (CIO interview, Aug 2026)", True, "in use", 2,
     "https://local12.com/health/ai-is-moving-into-trihealth-hospital-rooms-how-the-technology-is-changing-patient-care-cincinnati-fall-cancer-cameras-terri-hanlon-bremer-imaging"),
    ("TriHealth", "Lung-nodule assessment with RevealDx, starting with a clinical study", True, "study", 1,
     "https://www.trihealth.com/news/trihealth-advancement-lung-cancer-ai"),
    ("TriHealth", "Enterprise AI workforce; move of Epic to Microsoft Azure (Apr 2026)", False, "infrastructure", 1,
     "https://www.trihealth.com/news/trihealth-invests-in-ai-workforce-to-drive-enterprise-wide-innovation"),
    ("Cincinnati Children's", "AI-enhanced ECGs, anxiety-screening models, imaging AI research centre", True, "research", 1,
     "https://scienceblog.cincinnatichildrens.org/pediatric-ecg-may-find-new-uses-via-ai-enhancement/"),
    ("Cincinnati Children's", "AI-first virtual care platform (vendor release)", True, "in use", 3,
     "https://www.prnewswire.com/news-releases/cincinnati-childrens-is-exceeding-patient-expectations-with-ai-first-thinkandor-302387685.html"),
    ("UC Health", "AI for detection and diagnosis (press report, tool not named)", True, "unclear", 3,
     "https://news.yahoo.com/cincinnati-hospitals-artificial-intelligence-chatgpt-030509336.html"),
    ("UC Health", "Laudio platform for frontline managers", False, "in use", 3, "https://hitconsultant.net/?p=84626"),
    ("St. Elizabeth Healthcare", "AI for detection and diagnosis (press report, tool not named)", True, "unclear", 3,
     "https://news.yahoo.com/cincinnati-hospitals-artificial-intelligence-chatgpt-030509336.html"),
]

d = pd.read_csv(P("data", "h20_school_districts_sample.csv"), dtype={"leaid": str})
d[["code", "established_by", "detail", "source"]] = pd.DataFrame([H20[x] for x in d.leaid], index=d.index)
d.to_csv(P("data", "h20_school_ai_policies.csv"), index=False)
I = pd.DataFrame(H21, columns=["institution", "type", "staff_ai_policy", "ai_budget_item", "notes", "source"])
I.to_csv(P("data", "h21_public_institutions_ai.csv"), index=False)
pd.DataFrame(H21_CONTEXT, columns=["institution", "rule_or_policy", "source"]).to_csv(P("data", "h21_context_outside_sample.csv"), index=False)
H = pd.DataFrame(H22, columns=["system", "use", "patient_facing", "stage", "grade", "source"])
H.to_csv(P("data", "h22_hospital_ai.csv"), index=False)

with open(P("output", "h20_h22_trace.txt"), "w", encoding="utf-8") as fh:
    def w(*a):
        print(*a); print(*a, file=fh)
    for st, g in d.groupby(d.state == "OH"):
        lab = "Ohio" if st else "Kentucky/Indiana"
        w(f"H20 {lab}: {len(g)} districts, {int(g.enrollment.sum()):,} students")
        w("  by code:", g.code.value_counts().to_dict())
        w("  policy found, text seen:", int(((g.code == 'policy found') & (g.established_by == 'policy text seen')).sum()))
        w("  enrollment share in 'policy found' districts:", round(g.loc[g.code == "policy found", "enrollment"].sum() / g.enrollment.sum(), 3))
    w("\nH21:", I.staff_ai_policy.value_counts().to_dict())
    c = H[(H.grade <= 2) & H.patient_facing]
    w("\nH22 systems with grade 1-2 patient-facing AI in use:", sorted(c[c.stage == "in use"].system.unique()))
    w("H22 systems with grade 1-2 patient-facing AI at any stage:", sorted(c.system.unique()))
    w("H22 systems with none at grade 1-2:", sorted(set(H.system) - set(c.system)))
