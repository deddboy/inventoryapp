import streamlit as st
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, text
from contextlib import contextmanager

st.set_page_config(page_title="Boys & Girls Club – IT Inventory", layout="wide")
st.title("Boys & Girls Club – IT Inventory")

# === Config ===
PASSWORD = "iamapassword"
DB_PATH = Path("assets.db")
ENGINE = create_engine(f"sqlite:///{DB_PATH}")
TABLE = "assets"

@contextmanager
def tx():
    conn = ENGINE.begin()
    try:
        yield conn
    finally:
        conn.commit()

def read_db():
    try:
        with tx() as conn:
            return pd.read_sql(f"SELECT * FROM {TABLE}", conn)
    except Exception:
        return pd.DataFrame()

def write_db(data):
    df = read_db()
    new_df = pd.DataFrame([data])
    full_df = pd.concat([df, new_df], ignore_index=True)
    full_df.to_sql(TABLE, ENGINE, if_exists="replace", index=False)

def delete_row(row_id):
    df = read_db()
    df = df[df["id"] != row_id]
    df.to_sql(TABLE, ENGINE, if_exists="replace", index=False)

# === Auth Check ===
can_edit = False
password = st.text_input("Enter password to enable editing:", type="password")
if password == PASSWORD:
    can_edit = True
    st.success("Edit access granted.")
elif password:
    st.error("Incorrect password.")

# === Add Inventory Sections (only if password is correct) ===
if can_edit:
    st.subheader("Add Inventory Item")

    def form_section(label, fields):
        with st.form(f"form_{label}", clear_on_submit=True):
            st.markdown(f"### {label}")
            values = {f: st.text_input(f) for f in fields}
            submitted = st.form_submit_button("Add Item")
            if submitted:
                values = {k: v for k, v in values.items() if v}  # remove empty
                if values:
                    values["Section"] = label
                    write_db(values)

    form_section("Laptop", ["Laptop Brand", "Laptop Number", "Number of Laptops"])
    form_section("Television", ["Television Brand", "Number of Televisions", "S/N"])
    form_section("Desktop", ["Desktop Brand", "S/N"])
    form_section("Tower", ["Tower Brand", "S/N"])
    form_section("Storage Device", ["Storage Device", "S/N"])
    form_section("Switch", ["Switch Brand", "Number of Switches", "S/N"])
    form_section("Radio", ["Radio Brand", "S/N"])
    form_section("Radio Charger", ["Radio Charger", "S/N"])
    form_section("Small Form Factor", ["Small Form Factor"])
    form_section("Adapter", ["Adapter"])
    form_section("Miscellaneous", ["Miscellaneous"])

# === Inventory Table (Visible to Everyone) ===
st.subheader("Current Inventory Table")
df = read_db()
if df.empty:
    st.info("No inventory records found.")
else:
    for idx, row in df.iterrows():
        delete_col, data_col = st.columns([1, 20])
        with delete_col:
            if can_edit:
                if st.button("❌", key=f"delete_{row['id']}"):
                    delete_row(row["id"])
                    st.experimental_rerun()
        with data_col:
            row_data = {k: v for k, v in row.items() if k != "id" and pd.notna(v) and v != ""}
            st.dataframe(pd.DataFrame([row_data]), use_container_width=True, hide_index=True)

