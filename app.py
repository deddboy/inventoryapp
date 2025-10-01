import streamlit as st
import pandas as pd

st.set_page_config(page_title="Inventory Manager", layout="wide")
st.title("Boys & Girls Club - IT Inventory")

# Initialize inventory
if "inventory" not in st.session_state:
    st.session_state.inventory = []

def add_entry(data):
    st.session_state.inventory.append(data)

# === Independent Forms ===

st.subheader("Laptop Entry")
with st.form("laptop_form", clear_on_submit=True):
    c1, c2, c3 = st.columns(3)
    with c1:
        laptop_brand = st.text_input("Laptop Brand", key="laptop_brand")
    with c2:
        laptop_number = st.text_input("Laptop Number", key="laptop_number")
    with c3:
        laptop_quantity = st.number_input("Number of Laptops", min_value=0, step=1, key="laptop_qty")
    if st.form_submit_button("Add Laptop Info"):
        add_entry({
            "Section": "Laptop",
            "Laptop Brand": laptop_brand,
            "Laptop Number": laptop_number,
            "Number of Laptops": laptop_quantity
        })

st.subheader("Desktop Entry")
with st.form("desktop_form", clear_on_submit=True):
    c1, c2, c3 = st.columns(3)
    with c1:
        mon_sn = st.text_input("Desktop Monitor and Serial Number", key="desktop_mon_sn")
    with c2:
        brand = st.text_input("Desktop Brand", key="desktop_brand")
    with c3:
        sn = st.text_input("Desktop Serial Number", key="desktop_sn")
    if st.form_submit_button("Add Desktop Info"):
        add_entry({
            "Section": "Desktop",
            "Desktop Monitor and SN": mon_sn,
            "Desktop Brand": brand,
            "Desktop SN": sn
        })

st.subheader("Tower Entry")
with st.form("tower_form", clear_on_submit=True):
    c1, c2 = st.columns(2)
    with c1:
        tower_brand = st.text_input("Tower Brand", key="tower_brand")
    with c2:
        tower_sn = st.text_input("Tower Serial Number", key="tower_sn")
    if st.form_submit_button("Add Tower Info"):
        add_entry({
            "Section": "Tower",
            "Tower Brand": tower_brand,
            "Tower SN": tower_sn
        })

st.subheader("Storage Devices")
with st.form("storage_form", clear_on_submit=True):
    storage = st.text_input("Storage Devices", key="storage")
    if st.form_submit_button("Add Storage Device"):
        add_entry({
            "Section": "Storage",
            "Storage Devices": storage
        })

st.subheader("Radio Equipment")
with st.form("radio_form", clear_on_submit=True):
    c1, c2 = st.columns(2)
    with c1:
        radio_brand = st.text_input("Radio Brand", key="radio_brand")
    with c2:
        radio_sn = st.text_input("Radio Serial Number", key="radio_sn")
    if st.form_submit_button("Add Radio Info"):
        add_entry({
            "Section": "Radio",
            "Radio Brand": radio_brand,
            "Radio SN": radio_sn
        })

st.subheader("Radio Charger Equipment")
with st.form("rc_form", clear_on_submit=True):
    c1, c2 = st.columns(2)
    with c1:
        rc_brand = st.text_input("Radio Charger Brand", key="rc_brand")
    with c2:
        rc_sn = st.text_input("Radio Charger Serial Number", key="rc_sn")
    if st.form_submit_button("Add Radio Charger Info"):
        add_entry({
            "Section": "Radio Charger",
            "Radio Charger Brand": rc_brand,
            "Radio Charger SN": rc_sn
        })

st.subheader("Small Form Factor")
with st.form("sff_form", clear_on_submit=True):
    sff = st.text_input("Small Form Factors", key="sff")
    if st.form_submit_button("Add Small Form Factor"):
        add_entry({
            "Section": "Small Form Factor",
            "Small Form Factors": sff
        })

st.subheader("Adapters")
with st.form("adapters_form", clear_on_submit=True):
    adapters = st.text_input("Adapters and Brand", key="adapters")
    if st.form_submit_button("Add Adapter"):
        add_entry({
            "Section": "Adapters",
            "Adapters and Brand": adapters
        })

st.subheader("Miscellaneous")
with st.form("misc_form", clear_on_submit=True):
    misc = st.text_input("Miscellaneous", key="misc")
    if st.form_submit_button("Add Miscellaneous Item"):
        add_entry({
            "Section": "Miscellaneous",
            "Miscellaneous": misc
        })

# === Output View (clean, trimmed, Excel-style) ===

if st.session_state.inventory:
    st.header("Current Inventory Table")
    for idx, item in enumerate(st.session_state.inventory):
        delete_col, data_col = st.columns([1, 20])
        with delete_col:
            if st.button("❌", key=f"delete_{idx}"):
                st.session_state.inventory.pop(idx)
                st.experimental_rerun()
        with data_col:
            filtered = {k: v for k, v in item.items() if v not in [None, "", 0]}
            df = pd.DataFrame([filtered])
            st.dataframe(df, use_container_width=True, hide_index=True)
else:
    st.info("No inventory items added yet.")

