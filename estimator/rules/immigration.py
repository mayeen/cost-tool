"""
Immigration rules data
"""
#todo need to revisit to check the immigration rules  
from datetime import date
from decimal import Decimal

RULES_CHECKED = date(2026, 11, 20)

# Official sources
SOURCES = {
    "ssw_overview": {
        "title": "GOV.UK: Senior or Specialist Worker visa",
        "url": "https://www.gov.uk/senior-specialist-worker-visa",
    },
    "ssw_eligibility": {
        "title": "GOV.UK: Senior or Specialist Worker visa: eligibility",
        "url": "https://www.gov.uk/senior-specialist-worker-visa/eligibility",
    },
    "ssw_costs": {
        "title": "GOV.UK: Senior or Specialist Worker visa: how much it costs",
        "url": "https://www.gov.uk/senior-specialist-worker-visa/how-much-it-costs",
    },
    "ssw_documents": {
        "title": "GOV.UK: Senior or Specialist Worker visa: documents you'll need to apply",
        "url": "https://www.gov.uk/senior-specialist-worker-visa/documents-you-need-to-apply",
    },
    "eu_swiss_visitors": {
        "title": "GOV.UK: Visiting the UK as an EU, EEA or Swiss citizen",
        "url": "https://www.gov.uk/guidance/visiting-the-uk-as-an-eu-eea-or-swiss-citizen",
    },
    "eta_apply": {
        "title": "GOV.UK: Apply for an electronic travel authorisation (ETA)",
        "url": "https://www.gov.uk/eta/apply",
    },
    "eta_can_do": {
        "title": "GOV.UK: What you can and cannot do with an ETA",
        "url": "https://www.gov.uk/eta/what-you-can-cannot-do",
    },
    "visitor_permitted": {
        "title": "Immigration Rules: Appendix Visitor: Permitted Activities (PA 4)",
        "url": "https://www.gov.uk/guidance/immigration-rules/immigration-rules-appendix-visitor-permitted-activities",
    },
    "sponsor_licence": {
        "title": "GOV.UK: Sponsorship: apply for your licence",
        "url": "https://www.gov.uk/uk-visa-sponsorship-employers/apply-for-your-licence",
    },
    "sponsor_licence_types": {
        "title": "GOV.UK: Sponsorship: types of licence",
        "url": "https://www.gov.uk/uk-visa-sponsorship-employers/types-of-licence",
    },
    "sponsor_cos": {
        "title": "GOV.UK: Sponsorship: certificates of sponsorship",
        "url": "https://www.gov.uk/uk-visa-sponsorship-employers/certificates-of-sponsorship",
    },
    "sponsor_isc": {
        "title": "GOV.UK: Sponsorship: immigration skills charge",
        "url": "https://www.gov.uk/uk-visa-sponsorship-employers/immigration-skills-charge",
    },
    "sponsor_duties": {
        "title": "GOV.UK: Sponsorship: your responsibilities",
        "url": "https://www.gov.uk/uk-visa-sponsorship-employers/your-responsibilities",
    },
    "ihs": {
        "title": "GOV.UK: Healthcare surcharge: how much you pay",
        "url": "https://www.gov.uk/healthcare-immigration-application/how-much-pay",
    },
    "gt_overview": {
        "title": "GOV.UK: Graduate Trainee visa",
        "url": "https://www.gov.uk/graduate-trainee-visa",
    },
    "gt_eligibility": {
        "title": "GOV.UK: Graduate Trainee visa: eligibility",
        "url": "https://www.gov.uk/graduate-trainee-visa/eligibility",
    },
    "gt_costs": {
        "title": "GOV.UK: Graduate Trainee visa: how much it costs",
        "url": "https://www.gov.uk/graduate-trainee-visa/how-much-it-costs",
    },
    "ss_overview": {
        "title": "GOV.UK: Service Supplier visa",
        "url": "https://www.gov.uk/service-supplier-visa",
    },
    "ss_costs": {
        "title": "GOV.UK: Service Supplier visa: how much it costs",
        "url": "https://www.gov.uk/service-supplier-visa/how-much-it-costs",
    },
    "ssw_family": {
        "title": "GOV.UK: Senior or Specialist Worker visa: your partner and children",
        "url": "https://www.gov.uk/senior-specialist-worker-visa/your-partner-and-children",
    },
    "gt_family": {
        "title": "GOV.UK: Graduate Trainee visa: your partner and children",
        "url": "https://www.gov.uk/graduate-trainee-visa/your-partner-and-children",
    },
    "ss_family": {
        "title": "GOV.UK: Service Supplier visa: your partner and children",
        "url": "https://www.gov.uk/service-supplier-visa/your-partner-and-children",
    },
}

EMPLOYER_DUTIES = [
    {
        "section": "employer_duty",
        "title": "Assign a certificate of sponsorship",
        "summary": "The employer must pay the certificate fee itself for Global "
                    "Business Mobility routes.",
        "source": [("sponsor_cos",
                    "You must pay the certificate of sponsorship fee yourself",
                    "person on any of the Global Business Mobility routes")],
    },
    {
        "section": "employer_duty",
        "title": "Monitor sponsored workers",
        "summary": "Keep HR systems to monitor immigration status, keep document copies "
                    "and right to work checks, track attendance and report problems to UKVI.",
        "source": [("sponsor_duties",
                    "You must have HR systems in place that let you",
                    "report to UKVI if there is a problem")],
    },
    {
        "section": "employer_duty",
        "title": "Report business changes",
        "summary": "Report significant changes in the business within 20 working days.",
        "source": [("sponsor_duties",
                    "You must report any significant changes in your own circumstances "
                    "within 20 working days")],
    },
]

def family_requirements(key):
    """Family cards. Every Global Business Mobility visa page has the same wording,
    so only the source page changes."""
    return [
        {
            "section": "family",
            "title": "Who can come",
            "summary": "A husband, wife, civil partner or unmarried partner, and children under 18.",
            "source": [(key, "your husband, wife, civil partner or unmarried partner",
                        "your child under 18")],
        },
        {
            "section": "family",
            "title": "Unmarried partner",
            "summary": "Must have lived together in a relationship for at least 2 years "
                       "when applying.",
            "source": [(key, "been living together in a relationship for at least 2 years "
                             "when you apply")],
        },
        {
            "section": "family",
            "title": "Separate applications",
            "summary": "Each family member applies separately and pays the visa fee.",
            "source": [(key, "Each family member will need to complete a separate application "
                             "and pay the visa fee")],
        },
        {
            "section": "family",
            "title": "Money to support them",
            "summary": "£285 for a partner, £315 for one child and £200 for each additional "
                       "child, unless the employer covers them on the certificate of sponsorship.",
            "source": [(key, "£285 for your partner", "£200 for each additional child"),
                       (key, "this must be confirmed on your certificate of sponsorship")],
        },
        {
            "section": "family",
            "title": "Work and study",
            "summary": "They can work, except as a sportsperson or coach, and study.",
            "source": [(key, "work, except as a sportsperson or coach")],
        },
    ]

# Visa: Senior or Specialist Worker (Global Business Mobility)
SSW_VISA = {
    "key": "ssw",
    "name": "Senior or Specialist Worker visa (Global Business Mobility)",

    # thresholds for the eligibility check
    "thresholds": {
        "min_salary_gbp": Decimal("52500"),
        "salary_rule": "or the job's going rate, whichever is higher",
        "salary_source": [("ssw_eligibility", "You must be paid at least £52,500")],

        "high_earner_gbp": Decimal("73900"),
        "min_months_with_employer": 12,
        "months_source": [("ssw_eligibility",
                           "you must have worked for your employer outside the UK "
                           "for at least 12 months")],

        "max_stay_months": 60,
        "length_source": [("ssw_overview", "for whichever is shorter of", "5 years")],
        "visa_extra_days": 14,

         "also_required": [
            {
                "label": "Eligible occupation",
                "text": "The job must be on the list of eligible occupations.",
                "source": [("ssw_eligibility", "on the list of eligible occupations")],
            },
        ],
    },

    "requirements": [
        #  Work permit
        {
            "section": "work_permit",
            "title": "Senior or Specialist Worker visa",
            "summary": "For moving to an eligible job at the employer's UK branch.",
            "source": [("ssw_overview",
                        "allows you to come to or stay in the UK to do an eligible job")],
        },
        {
            "section": "work_permit",
            "title": "Visa length",
            "summary": "The time on the certificate of sponsorship plus 14 days, "
                       "or 5 years, whichever is shorter.",
            "source": [("ssw_overview", "for whichever is shorter of", "5 years")],
        },

        #  Passport
        {
            "section": "passport",
            "title": "Needed for the visa application",
            "summary": "The visa application needs a valid passport or other document "
                       "showing identity and nationality.",
            "source": [("ssw_documents",
                        "a valid passport or other document that shows your identity and nationality")],
        },

        #  Employer duties
        {
            "section": "employer_duty",
            "title": "Hold a Worker sponsor licence",
            "summary": "The Senior or Specialist Worker visa falls under the Worker licence.",
            "source": [("sponsor_licence_types",
                        "Senior or Specialist Worker visa (Global Business Mobility)")],
        },

        {
            "section": "employer_duty",
            "title": "Pay the Immigration Skills Charge",
            "summary": "Applies to this visa. The exemption covers EU nationals only, "
                       "so it does not cover a Swiss national.",
            "source": [("sponsor_isc",
                        "You will not have to pay the charge if all of the following apply",
                        "they are a national of an EU country")],
        },

    ] + EMPLOYER_DUTIES + family_requirements("ssw_family"),

    "costs": [
        {
            "key": "visa_fee",
            "name": "Visa application (from outside the UK)",
            "basis": "visa_length",
            "band_years": 3,
            "up_to_3_years": Decimal("819"),
            "over_3_years": Decimal("1618"),
            "source": [("ssw_costs", "£819 per person", "£1,618 per person")],
        },
        {
            "key": "ihs",
            "name": "Immigration Health Surcharge",
            "basis": "per_year_half_bands",
            "per_year": Decimal("1035"),
            "source": [("ihs", "£1,035 per year for all other visa and immigration applications")],
        },
        {
            "key": "cos",
            "name": "Certificate of sponsorship",
            "basis": "one_off",
            "amount": Decimal("525"),
            "source": [("sponsor_cos", "Worker (except workers on the International Sportsperson visa)", "£525")],
        },
        {
            "key": "isc",
            "name": "Immigration Skills Charge (medium or large sponsor)",
            "basis": "first_12_then_6",
            "first_12_months": Decimal("1320"),
            "each_extra_6_months": Decimal("660"),
            "source": [("sponsor_isc", "£1,320", "£660")],
        },
        {
            "key": "licence",
            "name": "Sponsor licence (medium or large)",
            "basis": "one_off",
            "amount": Decimal("1682"),
            "only_if_no_licence": True,
            "source": [("sponsor_licence", "£1,682")],
        },
    ],

    "timeline": [
        {
            "name": "Sponsor licence",
            "duration": "Usually under 8 weeks",
            "weeks": 8,
            "only_if_no_licence": True,
            "source": [("sponsor_licence", "Most applications are dealt with in less than 8 weeks")],
        },
        {
            "name": "Visa decision",
            "duration": "Usually 3 weeks",
            "weeks": 3,
            "source": [("ssw_overview", "usually get a decision on your visa within", "3 weeks")],
        },
    ],

    "assumptions": [
        "The UK sponsor is medium or large. Small sponsors pay £611 for the licence "
        "and £480 + £240 per extra 6 months for the skills charge.",
        "The UK host company does not yet hold a sponsor licence, so the licence fee "
        "and its waiting time are included.",
        "The job is an eligible occupation and the salary meets its going rate.",
        "The visa salary check uses base salary only. Bonus is not counted.",
        "The Immigration Health Surcharge is charged on the visa length (assignment "
        "plus 14 days). A part year of 6 months or less costs half a year.",
        "For the Immigration Skills Charge, a part 6-month period counts as a full one.",

    ],
}

# Visa: Graduate Trainee (Global Business Mobility)
GT_VISA = {
    "key": "gt",
    "name": "Graduate Trainee visa (Global Business Mobility)",

    # thresholds for the eligibility check
    "thresholds": {
        "min_salary_gbp": Decimal("27300"),
        "salary_rule": "or 70% of the job's going rate, whichever is higher",
        "salary_source": [("gt_eligibility", "You must be paid at least £27,300 or 70% of the")],

        "min_months_with_employer": 3,
        "months_source": [("gt_eligibility",
                           "You must have worked for your employer outside of the UK "
                           "for 3 months immediately before the date you apply")],

        "max_stay_months": 12,
        "length_source": [("gt_overview", "for whichever is shorter of", "12 months")],
        "visa_extra_days": 14,

        "also_required": [
            {
                "label": "Graduate training programme",
                "text": "The job must be part of a graduate training programme for a "
                        "managerial or specialist role.",
                "source": [("gt_overview",
                            "part of a graduate training programme for a managerial or specialist role")],
            },
        ],
    },

    "requirements": [
        #  Work permit
        {
            "section": "work_permit",
            "title": "Graduate Trainee visa",
            "summary": "For moving to the employer's UK branch as part of a graduate "
                       "training programme.",
            "source": [("gt_overview",
                        "allows you to come to or stay in the UK to work for your employer "
                        "in their UK branch")],
        },
        {
            "section": "work_permit",
            "title": "Visa length",
            "summary": "The time on the certificate of sponsorship plus 14 days, "
                       "or 12 months, whichever is shorter.",
            "source": [("gt_overview", "for whichever is shorter of", "12 months")],
        },

        #  Employer duties
        {
            "section": "employer_duty",
            "title": "Hold a Temporary Worker sponsor licence",
            "summary": "The Graduate Trainee visa falls under the Temporary Worker licence.",
            "source": [("sponsor_licence_types", "Graduate Trainee (Global Business Mobility)")],
        },
        {
            "section": "employer_duty",
            "title": "No Immigration Skills Charge",
            "summary": "The charge only applies to the Skilled Worker and Senior or "
                       "Specialist Worker visas.",
            "source": [("sponsor_isc",
                        "applying for a Skilled Worker or Senior or Specialist Worker visa")],
        },
    ] + EMPLOYER_DUTIES+ family_requirements("gt_family"),

    "costs": [
        {
            "key": "visa_fee",
            "name": "Visa application (from outside the UK)",
            "basis": "one_off",
            "amount": Decimal("340"),
            "source": [("gt_costs", "pay the £340 application fee")],
        },
        {
            "key": "ihs",
            "name": "Immigration Health Surcharge",
            "basis": "per_year_half_bands",
            "per_year": Decimal("1035"),
            "source": [("ihs", "£1,035 per year for all other visa and immigration applications")],
        },
        {
            "key": "cos",
            "name": "Certificate of sponsorship",
            "basis": "one_off",
            "amount": Decimal("55"),
            "source": [("sponsor_cos", "Temporary Worker", "£55")],
        },
        {
            "key": "licence",
            "name": "Sponsor licence (Temporary Worker)",
            "basis": "one_off",
            "amount": Decimal("611"),
            "only_if_no_licence": True,
            "source": [("sponsor_licence", "Temporary Worker", "£611")],
        },
    ],

    "timeline": [
        {
            "name": "Sponsor licence",
            "duration": "Usually under 8 weeks",
            "weeks": 8,
            "only_if_no_licence": True,
            "source": [("sponsor_licence", "Most applications are dealt with in less than 8 weeks")],
        },
        {
            "name": "Visa decision",
            "duration": "Usually 3 weeks",
            "weeks": 3,
            "source": [("gt_overview", "usually get a decision on your visa within 3 weeks")],
        },
    ],

    "assumptions": [
        "The UK host company does not yet hold a sponsor licence, so the Temporary Worker "
        "licence fee and its waiting time are included. The fee is £611 for any sponsor size.",
        "The job is part of a graduate training programme and the salary meets its going rate.",
        "The visa salary check uses base salary only. Bonus is not counted.",
    ],
}

# Visa: Service Supplier (Global Business Mobility)
SS_VISA = {
    "key": "ss",
    "name": "Service Supplier visa (Global Business Mobility)",

    # thresholds for the eligibility check (no salary rule for this visa)
    "thresholds": {
        "min_months_with_employer": 12,
        "months_source": [("ss_overview",
                           "have worked for your employer for at least 12 months outside the UK")],

        "max_stay_months": 12,
        "length_source": [("ss_overview",
                           "You can stay for whichever is the shorter of",
                           "6 months or 12 months")],
        "visa_extra_days": 14,

        "also_required": [
            {
                "label": "Trade agreement contract",
                "text": "The employee must provide a service to a UK business under a "
                        "contract covered by a valid international trade agreement.",
                "source": [("ss_overview",
                            "be providing a service to a UK business under a contract that "
                            "is covered by a valid international trade agreement")],
            },
        ],
    },

    "requirements": [
        #  Work permit
        {
            "section": "work_permit",
            "title": "Service Supplier visa",
            "summary": "For providing services to a UK company under a contract.",
            "source": [("ss_overview",
                        "if you have a contract to provide services for a UK company")],
        },
        {
            "section": "work_permit",
            "title": "Visa length",
            "summary": "The time on the certificate of sponsorship plus 14 days, or "
                       "6 or 12 months depending on the trade agreement, whichever is shorter.",
            "source": [("ss_overview",
                        "You can stay for whichever is the shorter of",
                        "6 months or 12 months")],
        },

        #  Employer duties
        {
            "section": "employer_duty",
            "title": "Hold a Temporary Worker sponsor licence",
            "summary": "The Service Supplier visa falls under the Temporary Worker licence.",
            "source": [("sponsor_licence_types", "Service Supplier (Global Business Mobility)")],
        },
        {
            "section": "employer_duty",
            "title": "No Immigration Skills Charge",
            "summary": "The charge only applies to the Skilled Worker and Senior or "
                       "Specialist Worker visas.",
            "source": [("sponsor_isc",
                        "applying for a Skilled Worker or Senior or Specialist Worker visa")],
        },
    ] + EMPLOYER_DUTIES + family_requirements("ss_family"),

    "costs": [
        {
            "key": "visa_fee",
            "name": "Visa application (from outside the UK)",
            "basis": "one_off",
            "amount": Decimal("340"),
            "source": [("ss_costs", "pay the £340 application fee")],
        },
        {
            "key": "ihs",
            "name": "Immigration Health Surcharge",
            "basis": "per_year_half_bands",
            "per_year": Decimal("1035"),
            "source": [("ihs", "£1,035 per year for all other visa and immigration applications")],
        },
        {
            "key": "cos",
            "name": "Certificate of sponsorship",
            "basis": "one_off",
            "amount": Decimal("55"),
            "source": [("sponsor_cos", "Temporary Worker", "£55")],
        },
        {
            "key": "licence",
            "name": "Sponsor licence (Temporary Worker)",
            "basis": "one_off",
            "amount": Decimal("611"),
            "only_if_no_licence": True,
            "source": [("sponsor_licence", "Temporary Worker", "£611")],
        },
    ],

    "timeline": [
        {
            "name": "Sponsor licence",
            "duration": "Usually under 8 weeks",
            "weeks": 8,
            "only_if_no_licence": True,
            "source": [("sponsor_licence", "Most applications are dealt with in less than 8 weeks")],
        },
        {
            "name": "Visa decision",
            "duration": "Usually 3 weeks",
            "weeks": 3,
            "source": [("ss_overview", "usually get a decision on your visa within", "3 weeks")],
        },
    ],

    "assumptions": [
        "The UK host company does not yet hold a sponsor licence, so the Temporary Worker "
        "licence fee and its waiting time are included. The fee is £611 for any sponsor size.",
        "The contract with the UK client is covered by a trade agreement that allows "
        "12 months. Under some agreements the limit is 6 months.",
        "The employee provides the service as an employee of the Swiss company, "
        "not as self-employed.",
    ],
}
# Route: Switzerland -> UK, Swiss national
CH_TO_GB_SWISS = {
    # true whichever visa is used
    "common": {
        "requirements": [
            #  Work permit
            {
                "section": "work_permit",
                "title": "Work visa needed",
                "summary": "Swiss citizens coming to work in the UK for longer than 6 months "
                           "need a visa.",
                "source": [("eu_swiss_visitors",
                            "to work in the UK for longer than 6 months, they need to apply for a visa")],
            },

            #  Business visit
            {
                "section": "business_visit",
                "title": "No visa needed, but an ETA is",
                "summary": "Swiss citizens need an electronic travel authorisation (ETA) "
                           "to visit the UK without a visa.",
                "source": [("eu_swiss_visitors",
                            "need an electronic travel authorisation (ETA) to travel to the UK without a visa")],
            },
            {
                "section": "business_visit",
                "title": "What the visit can include",
                "summary": "Meetings, conferences and seminars; negotiating and signing "
                           "deals and contracts.",
                "source": [("visitor_permitted",
                            "attend meetings, conferences, seminars",
                            "negotiate and sign deals and contracts")],
            },
            {
                "section": "business_visit",
                "title": "No work allowed on the visit",
                "summary": "No paid or unpaid work for a UK company. The job can only "
                           "start once the work visa is granted.",
                "source": [("eta_can_do", "do paid or unpaid work for a UK company")],
            },
            {
                "section": "business_visit",
                "title": "ETA cost",
                "summary": "£20 to apply.",
                "source": [("eta_apply", "It costs £20 to apply online or through the UK ETA app")],
            },
            {
                "section": "business_visit",
                "title": "ETA validity",
                "summary": "Valid for 2 years or until the passport expires, whichever is sooner.",
                "source": [("eta_apply",
                            "An ETA lasts for 2 years or until your passport expires, whichever is sooner")],
            },

            #  Passport
            {
                "section": "passport",
                "title": "Passport required",
                "summary": "A Swiss ID card can only be used in listed cases, such as EU "
                           "Settlement Scheme status or a frontier worker permit. None apply "
                           "here, so the employee needs a passport.",
                "source": [("eu_swiss_visitors",
                            "You can use a valid national identity card to enter the UK",
                            "have a frontier worker permit")],
            },
            {
                "section": "passport",
                "title": "Validity",
                "summary": "The passport must be valid for the whole time in the UK.",
                "source": [("eu_swiss_visitors",
                            "This must be valid for the whole time you are in the UK")],
            },
            {
                "section": "passport",
                "title": "ETA linked to the passport",
                "summary": "The ETA is linked to the passport used to apply for it.",
                "source": [("eta_apply", "Your ETA will be linked to the passport you applied with")],
            },
        ],

        "costs": [
            {
                "key": "eta",
                "name": "ETA for the business visit",
                "basis": "one_off",
                "amount": Decimal("20"),
                "source": [("eta_apply", "It costs £20 to apply online or through the UK ETA app")],
            },
        ],

        "timeline": [
            {
                "name": "ETA for the business visit",
                "duration": "1 to 3 working days",
                "weeks": 0,
                "parallel": True,
                "source": [("eta_apply", "usually get a decision by email within a day, but it can take up to 3 working days")],
            },
        ],

        "assumptions": [
            "The Swiss company stays the employer; the UK subsidiary hosts the employee "
            "and runs payroll.",
            "The employer pays all immigration costs.",
        ],
    },

    # candidate visas, each checked separately against its thresholds
    "visas": [

        SSW_VISA,
        GT_VISA,
        SS_VISA,
    ],
}


# Route registry (home country, host country, nationality)
ROUTES = {
    ("CH", "GB", "swiss"): CH_TO_GB_SWISS,
}

def get_route(home, host, nationality):
    return ROUTES.get((home, host, nationality))

