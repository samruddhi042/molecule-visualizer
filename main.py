import ssl
import os
import threading
import requests
import random
import streamlit as st
import py3Dmol
import pubchempy as pcp
from rdkit import Chem
from rdkit.Chem import rdPartialCharges
import matplotlib.pyplot as plt
from io import BytesIO
import re  # ✅ Added for improved keyword matching

# Fix SSL
ssl._create_default_https_context = ssl._create_unverified_context

# Streamlit config
st.set_page_config(page_title="3D Molecule Master Explorer", page_icon="🧪", layout="wide")

# Title Header
st.markdown("""
    <div style='text-align: center; padding: 1rem; background: linear-gradient(90deg, #4CAF50, #2E7D32); border-radius: 12px;'>
        <h1 style='color: white;'>🔬 Molecule Master Explorer 🚀</h1>
        <p style='color: white;'>Dive into the world of molecules — visualize, compare, and explore applications!</p>
    </div>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("⚙️ Controls")
bg_color = st.sidebar.selectbox("Background Color", ["black", "white", "lightgrey", "transparent"])
style_option = st.sidebar.selectbox("Molecule Style", ["stick", "sphere", "line", "cross", "cartoon"])
show_labels = st.sidebar.checkbox("🥇 Show Atom Labels", value=True)
show_charges = st.sidebar.checkbox("🔋 Show Partial Charges (Simulator)", value=False)
surprise_clicked = st.sidebar.button("🍱 Surprise Me (Molecule of the Day)")

molecule_list = ["Water", "Glucose", "Aspirin", "Caffeine", "Ibuprofen", "Ethanol", "Vitamin C", "Acetone"]

# ✅ Expanded dictionary for natural language queries
known_molecules = {
    "coffee": "Caffeine",
    "pain": "Ibuprofen",
    "fever": "Paracetamol",
    "headache": "Aspirin",
    "energy": "Glucose",
    "alcohol": "Ethanol",
    "disinfectant": "Ethanol",
    "vitamin": "Vitamin C",
    "sugar": "Glucose",
    "antioxidant": "Vitamin C",
    "anti-inflammatory": "Ibuprofen",
    "stimulant": "Caffeine",
    "sedative": "Diazepam",
    "antibiotic": "Penicillin",
    "blood thinner": "Aspirin",
    "pain reliever": "Paracetamol",
    "headache remedy": "Aspirin",
    "cold medicine": "Paracetamol",
    "painkiller": "Ibuprofen",
    "molecular stimulant": "Caffeine",
}

def get_description(cid):
    try:
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{cid}/JSON/"
        response = requests.get(url)
        data = response.json()

        def extract_use_info(sections):
            for section in sections:
                heading = section.get("TOCHeading", "")
                if "Use" in heading or "Application" in heading:
                    for info in section.get("Information", []):
                        text = info.get("Value", {}).get("StringWithMarkup", [{}])[0].get("String", "")
                        if text:
                            return text.split('.')[0] + '.'
                if "Section" in section:
                    result = extract_use_info(section["Section"])
                    if result:
                        return result
        main_sections = data.get("Record", {}).get("Section", [])
        return extract_use_info(main_sections) or "No usage information available."
    except:
        return "No usage information available."

def get_mechanism_of_action(cid):
    try:
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug_view/data/compound/{cid}/JSON/"
        response = requests.get(url)
        data = response.json()

        def extract_moa_info(sections):
            for section in sections:
                heading = section.get("TOCHeading", "")
                if "Mechanism" in heading or "Action" in heading:
                    for info in section.get("Information", []):
                        text = info.get("Value", {}).get("StringWithMarkup", [{}])[0].get("String", "")
                        if text:
                            return text.split('.')[0] + '.'
                if "Section" in section:
                    result = extract_moa_info(section["Section"])
                    if result:
                        return result
        main_sections = data.get("Record", {}).get("Section", [])
        return extract_moa_info(main_sections) or "Mechanism of action not available."
    except:
        return "Mechanism of action not available."

def plot_activity_graph(cid=None):
    random.seed(cid)
    concentrations = [0.1, 0.3, 0.6, 1.0, 2.0]
    base_activity = random.randint(5, 20)
    increment = random.randint(15, 25)
    activities = [base_activity + i * increment for i in range(len(concentrations))]

    fig, ax = plt.subplots(figsize=(5, 4))
    ax.plot(concentrations, activities, marker='o')
    ax.set_title('Activity vs. Concentration')
    ax.set_xlabel('Concentration (mol/L)')
    ax.set_ylabel('Simulated Activity (AU)')
    ax.grid(True)
    st.pyplot(fig)

def render_molecule(molecule_name):
    try:
        compound = pcp.get_compounds(molecule_name.strip(), 'name')
        if not compound:
            st.error("❌ Molecule not found.")
            return
        compound = compound[0]
        cid = compound.cid
        url = f"https://pubchem.ncbi.nlm.nih.gov/rest/pug/compound/cid/{cid}/SDF?record_type=3d"
        response = requests.get(url)

        if response.status_code != 200:
            st.error("⚠️ 3D structure not available.")
            return

        sdf_data = response.text
        viewer = py3Dmol.view(width=500, height=500)
        viewer.addModel(sdf_data, 'sdf')
        viewer.setStyle({style_option: {}})
        viewer.setBackgroundColor(bg_color)
        viewer.zoomTo()

        mol = Chem.MolFromMolBlock(sdf_data)
        if mol:
            conf = mol.GetConformer()
            if show_labels:
                for atom in mol.GetAtoms():
                    pos = conf.GetAtomPosition(atom.GetIdx())
                    label = f"{atom.GetSymbol()} (Z={atom.GetAtomicNum()})"
                    viewer.addLabel(label, {
                        "position": {"x": pos.x, "y": pos.y, "z": pos.z},
                        "backgroundColor": "lightyellow",
                        "fontColor": "black",
                        "fontSize": 10
                    })
            if show_charges:
                rdPartialCharges.ComputeGasteigerCharges(mol)
                for atom in mol.GetAtoms():
                    charge = atom.GetDoubleProp("_GasteigerCharge")
                    color = "red" if charge < 0 else "blue"
                    pos = conf.GetAtomPosition(atom.GetIdx())
                    viewer.addSphere({
                        "center": {"x": pos.x, "y": pos.y, "z": pos.z},
                        "radius": 0.3,
                        "color": color,
                        "opacity": 0.5
                    })

        viewer.spin(True)

        tab1, tab2 = st.tabs(["3D Viewer", "Molecule Info"])
        with tab1:
            st.components.v1.html(viewer._make_html(), height=500)
        with tab2:
            st.markdown(f"**IUPAC Name:** {compound.iupac_name or molecule_name}")
            st.markdown(f"**Molecular Formula:** {compound.molecular_formula}")
            st.markdown(f"**Molecular Weight:** {compound.molecular_weight}")
            st.markdown(f"**CID:** [{cid}](https://pubchem.ncbi.nlm.nih.gov/compound/{cid})")
            st.markdown(f"**Mechanism of Action:** {get_mechanism_of_action(cid)}")
            st.markdown(f"**Uses & Applications:** {get_description(cid)}")
            plot_activity_graph()

    except Exception as e:
        st.error(f"🚨 Error occurred: {e}")

# ✅ Improved interpret function with word overlap check
@st.cache_data(show_spinner=False)
def interpret_molecule_query(natural_query):
    natural_query = natural_query.lower()
    words = set(re.findall(r'\w+', natural_query))  # tokenize to unique words
    
    for keyword, molecule in known_molecules.items():
        keyword_words = set(keyword.split())
        if keyword_words & words:  # if any keyword word is in query words
            return molecule

    try:
        results = pcp.get_compounds(natural_query, 'name')
        if results:
            return results[0].iupac_name or results[0].canonical_smiles
    except:
        pass

    return None

# Main input section
st.markdown("### 🔍 Enter Molecule Name")
user_input = st.text_input("", placeholder="e.g., Glucose, Aspirin")
if st.button("🚀 Visualize Molecule") and user_input.strip():
    render_molecule(user_input)

# AI Molecule Finder
st.markdown("### 🧠 AI Molecule Finder")
natural_query = st.text_input("Describe what you're looking for", placeholder="e.g., A stimulant found in coffee")

if st.button("🔍 AI Search & Visualize") and natural_query.strip():
    with st.spinner("🤖 Thinking..."):
        result_name = interpret_molecule_query(natural_query)
        if result_name:
            st.success(f"AI Suggests: `{result_name}`")
            render_molecule(result_name)
        else:
            st.error("No molecule suggestion found.")

# Surprise Me logic
if surprise_clicked:
    selected_molecule = random.choice(molecule_list)
    st.header("🍱 Molecule of the Day")
    st.markdown(f"**Today's Molecule:** `{selected_molecule}`")
    render_molecule(selected_molecule)

# Molecule comparison
st.markdown("---")
st.markdown("### ⚖️ Compare Two Molecules Side-by-Side")
col1, col2 = st.columns(2)

with col1:
    mol1 = st.text_input("🔬 Molecule 1", key="mol1", placeholder="e.g., Caffeine")
with col2:
    mol2 = st.text_input("🔬 Molecule 2", key="mol2", placeholder="e.g., Ibuprofen")

if st.button("📊 Compare Molecules") and mol1.strip() and mol2.strip():
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("### 🧪 Molecule 1")
        render_molecule(mol1)
    with c2:
        st.markdown("### 🧪 Molecule 2")
        render_molecule(mol2)

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center;'>💡 Made with ❤️ using Streamlit, PubChem, Py3Dmol, RDKit & Matplotlib • 2025</p>", unsafe_allow_html=True)
# End of main.py