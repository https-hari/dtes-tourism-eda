"""Code labels taken from docs/CODEs_for_Blocks_of_Sch211.xlsx (MoSPI)."""

SECTOR = {"1": "Rural", "2": "Urban"}

STATE = {"01": "Jammu & Kashmir", "02": "Himachal Pradesh", "03": "Punjab", "04": "Chandigarh",
         "05": "Uttarakhand", "06": "Haryana", "07": "Delhi", "08": "Rajasthan", "09": "Uttar Pradesh",
         "10": "Bihar", "11": "Sikkim", "12": "Arunachal Pradesh", "13": "Nagaland", "14": "Manipur",
         "15": "Mizoram", "16": "Tripura", "17": "Meghalaya", "18": "Assam", "19": "West Bengal",
         "20": "Jharkhand", "21": "Odisha", "22": "Chhattisgarh", "23": "Madhya Pradesh", "24": "Gujarat",
         "25": "Dadra & Nagar Haveli and Daman & Diu", "27": "Maharashtra", "28": "Andhra Pradesh",
         "29": "Karnataka", "30": "Goa", "31": "Lakshadweep", "32": "Kerala", "33": "Tamil Nadu",
         "34": "Puducherry", "35": "A & N Islands", "36": "Telangana", "37": "Ladakh"}

RELIGION = {"1": "Hinduism", "2": "Islam", "3": "Christianity", "4": "Sikhism", "5": "Jainism",
            "6": "Buddhism", "7": "Zoroastrianism", "9": "Others"}

SOCIAL_GROUP = {"1": "ST", "2": "SC", "3": "OBC", "9": "Others"}

# household type codes mean different things in rural and urban sectors
HH_TYPE_RURAL = {"1": "Self-employed in agriculture", "2": "Self-employed in non-agriculture",
                 "3": "Regular wage/salary in agriculture", "4": "Regular wage/salary in non-agriculture",
                 "5": "Casual labour in agriculture", "6": "Casual labour in non-agriculture", "9": "Others"}
HH_TYPE_URBAN = {"1": "Self-employed", "2": "Regular wage/salary", "3": "Casual labour", "9": "Others"}

GENDER = {"1": "Male", "2": "Female", "3": "Transgender"}
MARITAL = {"1": "Never married", "2": "Currently married", "3": "Widowed", "4": "Divorced/separated"}

PURPOSE = {"1": "Business", "2": "Holiday/leisure", "3": "Social", "4": "Pilgrimage/religious",
           "5": "Education/training", "6": "Health/medical", "7": "Shopping", "9": "Others"}

TRIP_TYPE = {"1": "Package", "2": "Non-package"}

MODE = {"01": "On foot", "02": "Bus", "03": "Train", "04": "Ship/boat", "05": "Air",
        "06": "Own transport (motorised)", "07": "Own transport (non-motorised)",
        "08": "Hired transport (motorised)", "10": "Hired transport (non-motorised)", "19": "Others"}
# grouping for the classification target: rare modes merged into 'Other'
MODE_GROUP = {"02": "Bus", "03": "Train", "05": "Air", "06": "Own vehicle", "08": "Hired vehicle",
              "01": "Other", "04": "Other", "07": "Other", "10": "Other", "19": "Other"}

STAY = {"01": "Hotel", "02": "Guest house", "03": "Dharamshala", "04": "Rented house",
        "05": "Homestay", "09": "Other commercial", "11": "Friends and relatives", "19": "Other non-commercial"}
STAY_COMMERCIAL = {k: ("Commercial" if k < "10" else "Non-commercial") for k in STAY}

DESTINATION = {"1": "Within district", "2": "Other district, same state",
               "3": "Other state", "4": "Port of departure (international)"}

MONTH = {f"{i:02d}": m for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], start=1)}

YES_NO = {"1": True, "2": False}
REIMBURSEMENT = {"1": "Yes, amount known", "2": "Yes, amount not known", "3": "No"}
