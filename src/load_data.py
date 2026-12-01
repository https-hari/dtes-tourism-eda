"""Build clean, linked tables from the raw DTES 2025-26 CSV files.

Run from the project folder:  python src/load_data.py
Reads raw/DTES25_26_CSV/*.csv (never modifies them) and writes processed/.
"""
from pathlib import Path
import pandas as pd
import codes as C

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "raw" / "DTES25_26_CSV"
OUT = ROOT / "processed"
OUT.mkdir(exist_ok=True)

HH_KEY = ["fsu_srno", "second_stage_stratum_no", "sample_hhld_no"]   # README: household primary key
TRIP_KEY = HH_KEY + ["srl_no_trip"]
DESIGN = ["sector", "state", "nss_region", "district", "stratum", "sub_stratum", "sub_round"]
TAIL = ["mult", "nst", "nstj", "subdvsn", "hld_listed", "hld_selected"]
DROP = ["round", "sch", "level", "typsamp", "FOD_sub_region", "sample_Suno", "sample_sub_divno"]


def read(name):
    # read everything as text first so codes like "01" keep their leading zero
    df = pd.read_csv(RAW / f"{name}_rev.csv", dtype=str)
    df["weight"] = pd.to_numeric(df["mult"]) / 100          # README: final weight = mult / 100
    return df


def to_num(df, cols):
    for c in cols:
        df[c] = pd.to_numeric(df[c], errors="coerce")
    return df


def save(df, name):
    try:
        df.to_parquet(OUT / f"{name}.parquet", index=False)
    except ImportError:
        df.to_csv(OUT / f"{name}.csv", index=False)
    print(f"{name:12s} {df.shape}")


# households: L1 (survey info) + L2 (household characteristics)
l1, l2 = read("l1"), read("l2")
l2 = l2.drop(columns=[c for c in l2.columns if c in l1.columns and c not in HH_KEY])
hh = l1.drop(columns=DROP).merge(l2, on=HH_KEY, how="left", validate="1:1")
hh = to_num(hh, ["hh_size", "hh_consumption_exp_last_month", "num_business_trips_365d", "num_social_trips_365d",
                 "num_education_trips_365d", "num_other_trips_365d"])
hh["sector_label"] = hh["sector"].map(C.SECTOR)
hh["state_name"] = hh["state"].map(C.STATE)
hh["religion_label"] = hh["religion"].map(C.RELIGION)
hh["social_group_label"] = hh["soc_group"].map(C.SOCIAL_GROUP)
hh["hh_type_label"] = [C.HH_TYPE_RURAL.get(t) if s == "1" else C.HH_TYPE_URBAN.get(t)
                       for s, t in zip(hh["sector"], hh["hh_type"])]
hh["mpce"] = hh["hh_consumption_exp_last_month"] / hh["hh_size"]   # monthly per-capita consumption
save(hh, "households")

# persons: L3
persons = to_num(read("l3").drop(columns=DROP), ["age"])
persons["gender_label"] = persons["gender"].map(C.GENDER)
persons["marital_label"] = persons["marital_status"].map(C.MARITAL)
save(persons, "persons")


def trips(level, exp_level, name):
    t = read(level)
    n_all = len(t)
    t = t[t["srl_no_trip"] != "99"]            # 99 = sentinel rows with no trip details
    print(f"{name}: dropped {n_all - len(t)} rows with srl_no_trip == 99")
    t = to_num(t, ["no_of_hhd_members_trip", "age", "nights_spent_outside_upr"])
    member_cols = ["trip_member_serial_no", "age", "trip_purpose"]
    trip_cols = [c for c in t.columns if c not in member_cols]
    members = t[TRIP_KEY + member_cols]
    trip = t.drop_duplicates(TRIP_KEY)[trip_cols]   # trip fields repeat on every member row
    agg = members.groupby(TRIP_KEY).agg(n_member_rows=("trip_member_serial_no", "size"),
                                       mean_age=("age", "mean"), max_age=("age", "max"),
                                       min_age=("age", "min")).reset_index()
    trip = trip.merge(agg, on=TRIP_KEY, how="left", validate="1:1").drop(columns=DROP + TAIL)
    exp = read(exp_level)
    money = [c for c in exp.columns if c not in TRIP_KEY + DESIGN + DROP + TAIL + ["weight", "type_of_trip"]]
    exp = to_num(exp, money)[TRIP_KEY + ["type_of_trip"] + money].rename(columns={"type_of_trip": "exp_type_of_trip"})
    out = trip.merge(exp, on=TRIP_KEY, how="left", validate="1:1", indicator="has_expenditure")
    out["has_expenditure"] = out["has_expenditure"].eq("both")
    out["purpose"] = out["leading_purpose_of_trip"].map(C.PURPOSE)
    out["trip_type"] = out["type_of_trip"].map(C.TRIP_TYPE)
    out["is_package"] = out["type_of_trip"].eq("1")
    out["mode"] = out["major_mode_of_travel"].map(C.MODE)
    out["mode_group"] = out["major_mode_of_travel"].map(C.MODE_GROUP)
    out["stay"] = out["major_type_of_stay"].map(C.STAY)
    out["stay_commercial"] = out["major_type_of_stay"].map(C.STAY_COMMERCIAL)
    out["destination"] = out["main_destination"].map(C.DESTINATION)
    out["dest_state_name"] = out["dest_state_port_departure"].map(C.STATE)
    out["month"] = out["trip_starting_month"].map(C.MONTH)
    out["sector_label"] = out["sector"].map(C.SECTOR)
    out["home_state_name"] = out["state"].map(C.STATE)
    save(members, f"{name}_members")
    save(out, name)


trips("l4", "l6", "trips365")   # overnight trips, 365-day reference (Block 5.1 + 6.1)
trips("l5", "l7", "trips30")    # overnight trips, 30-day reference (Block 5.2 + 6.2)

# same-day trips: L8
sameday = read("l8").drop(columns=DROP)
money = [c for c in sameday.columns if c not in TRIP_KEY + DESIGN + TAIL + ["weight", "numHhdMembersInTrip", "leadingTripPurpose"]]
save(to_num(sameday, money + ["numHhdMembersInTrip"]), "sameday")
