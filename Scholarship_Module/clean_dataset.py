import pandas as pd

df = pd.read_csv("formatted_scholarships.csv")


# ---------------- STATE ----------------

df["State"] = df["State"].replace({

    "All India": "NA",
    "All States": "NA",
    "All States/UTs": "NA",
    "All States and UTs": "NA",
    "All States and Union Territories": "NA",
    "Central Sector Scheme": "NA"

})


# ---------------- GENDER ----------------

df["Gender"] = df["Gender"].replace({

    "All": "NA",
    "Both": "Both",
    "Both Male / Female": "Both",
    "Both (with 30% reserved for women candidates)": "Both",
    "Girl Students": "Female",
    "No restriction": "NA",
    "No reservation/quota on the basis of category/religion/gender": "NA"

})


# ---------------- PARENT PROFESSION ----------------

df["Parent Profession"] = df["Parent Profession"].replace({

    "All": "NA",
    "No restriction": "NA",
    "Not Applicable": "NA",
    "Not specified": "NA",
    "No specific information": "NA",

    "Central Armed Police Forces /Assam Rifles personnel, States/UTs Police personnel":
        "CAPF / Assam Rifles / Police",

    "Beedi, Iron Ore Manganese & Chrome Ore Mines, Limestone & Dolomite Mines, Cine worker":
        "Beedi / Mine / Cine Worker",

    "RPF/RPSF personnel":
        "RPF Personnel"

})


# ---------------- INCOME ----------------

income_map = {

    "No income limit": "NA",
    "Not specified": "NA",

    "Annual family income should not exceed Rs. 6.00 lakhs":
        "Up to ₹6 Lakh",

    "Total family income should not exceed Rs.6.0 lakh per annum":
        "Up to ₹6 Lakh",

    "Rs. 8 lakh per annum":
        "Up to ₹8 Lakh",

    "Maximum Rs. 8 lakh per annum":
        "Up to ₹8 Lakh",

    "Rs. 8.00 Lakh or less per annum":
        "Up to ₹8 Lakh",

    "Parent / guardian’s annual income from all sources shall not exceed Rs 8.0 lakh":
        "Up to ₹8 Lakh",

    "Up to Rs. 8.00 lakh":
        "Up to ₹8 Lakh",

    "Up to Rs. 2.50 lakh":
        "Up to ₹2.5 Lakh",

    "Less than Rs. 2.5 lakhs per annum":
        "Up to ₹2.5 Lakh",

    "Rs. 2.5 lakh per annum":
        "Up to ₹2.5 Lakh",

    "Below Rs. 04.50 lakh per annum":
        "Up to ₹4.5 Lakh",

    "Upto Rs. 4.5 lakh per annum":
        "Up to ₹4.5 Lakh",

    "Not more than ₹ 3,50,000/- per annum":
        "Up to ₹3.5 Lakh"

}

df["Income"] = df["Income"].replace(income_map)


# ---------------- RELIGION ----------------

df["Religion"] = df["Religion"].replace({

    "All": "NA",
    "No restriction": "NA",
    "Not Applicable": "NA",
    "Not specified": "NA",
    "No specific information": "NA",
    "Scheduled Caste": "SC"

})


# ---------------- COMMUNITY ----------------

df["Community"] = df["Community"].replace({

    "All": "NA",
    "No restriction": "NA",
    "Not Applicable": "NA",
    "Not specified": "NA",
    "No specific information": "NA",

    "Scheduled Caste": "SC",
    "Scheduled Castes (SC)": "SC",

    "Scheduled Tribe (ST) students": "ST",

    "OBC, EBC and DNT": "OBC / EBC / DNT",
    "OBC, EBC, DNT": "OBC / EBC / DNT",

    "SC/ST/OBC/PH": "SC / ST / OBC / PwD",

    "Scheduled Castes, Scheduled Tribes, Socially and Economically Backward Classes (SEBC), Economically Weaker Sections (EWSs), Persons with Disabilities":
        "SC / ST / SEBC / EWS / PwD"

})


# ---------------- DISABILITY ----------------

df["Disability Status"] = df["Disability Status"].replace({

    "All": "NA",
    "No restriction": "NA",
    "Not Applicable": "NA",
    "Not specified": "NA",
    "No specific information": "NA",

    "Physically Challenged (PC)": "PwD",

    "Specially-abled student, having disability of not less than 40%":
        "40% and above",

    "40% or more disability as defined in ‘Rights of Persons with Disabilities Act, 2016’":
        "40% and above",

    "Benchmark Disability (40% or more disability)":
        "40% and above",

    "Students with Benchmark Disabilities (Disability of 40% or more)":
        "40% and above"

})


# ---------------- CATEGORY ----------------

df["Scholarship Category"] = df["Scholarship Category"].replace({

    "Merit basis": "Merit-based",
    "Merit-based Scholarship": "Merit-based",

    "Academic fee and maintenance allowance":
        "Academic Fee Assistance",

    "Degree":
        "Degree Scholarship",

    "Technical education":
        "Technical Education",

    "Postgraduate Degree":
        "Postgraduate",

    "Economically Weaker Section":
        "EWS",

    "Pre & Post-Matric":
        "Pre/Post Matric",

    "Undergraduate and Postgraduate":
        "UG & PG",

    "Post-graduate studies in Agricultural Sciences":
        "Agriculture PG",

    "Welfare-based Scholarship":
        "Welfare",

    "Central Sector Scheme":
        "Central Sector",

    "Wards of RPF/RPSF personnel":
        "RPF Scholarship",

    "Orphan, Wards of parents died due to Covid-19, Wards of Armed Forces and Central Paramilitary Forces martyred in action (Shaheed), Parent suffering from critical life threatening disease (Like Cancer etc.)":
        "Special Category",

    "Encouragement and support to orphans, wards of parents died due to Covid-19, wards of Armed Forces and Central Paramilitary Forces martyred in action (Shaheed) to pursue education":
        "Special Category",

    "Pre-Matric, Post-Matric, Top Class Education, National Overseas, National Fellowship, Free Coaching":
        "Multiple Scholarship Schemes",

    "Pre-Matric, Post-Matric, Top Class Education, National Fellowship, National Overseas, Free Coaching":
        "Multiple Scholarship Schemes"

})


# ---------------- REMOVE EXTRA COLUMNS ----------------

for col in ["0", "1", "2", "3", "4", "5"]:
    if col in df.columns:
        df.drop(columns=col, inplace=True)


# ---------------- SAVE ----------------

df.to_csv(
    "cleaned_scholarships.csv",
    index=False,
    encoding="utf-8"
)

print("Dataset cleaned successfully!")