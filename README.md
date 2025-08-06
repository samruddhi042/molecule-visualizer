# 🔬 Molecule Visualizer

**Explore the world of molecules with interactive 3D visualizations powered by Streamlit, Py3Dmol, RDKit, and PubChem!**


## 🧪 What is it?

**Molecule Visualizer** is a user-friendly, web-based tool for rendering and analyzing chemical structures in 3D. It helps students, educators, researchers, and chemistry enthusiasts explore molecular data, bonding, charges, and mechanisms of action — all within your browser.

---

## 🚀 Features

- 🔍 **Input any molecule** and instantly view its 3D structure.
- 🍱 **Surprise Me**: Explore a random molecule of the day.
- 🤖 **AI Molecule Finder**: Search using natural language queries like *"a pain reliever"*.
- ⚖️ **Compare Molecules Side-by-Side**.
- ⚡ **Simulate Partial Charges** using RDKit.
- 📈 **Mock Activity Graph**: Activity vs. concentration.
- 🧬 **Detailed Info**: IUPAC name, molecular weight, PubChem link, uses, and mechanism.

---

## 📸 Screenshots

### 🔬 Main Interface
A user-friendly interface to input molecules, change display settings, and view them in 3D.
![Main UI](assets/main_ui.png)

---

### 📖 Molecule Details
Displays IUPAC name, molecular formula, weight, CID, mechanism of action, and uses.
| Molecule Info Panel 1 | Molecule Info Panel 2 |
|-----------------------|-----------------------|
| ![Molecule Info 1](assets/molecule_info1.png) | ![Molecule Info 2](assets/molecule_info2.png) |

---

### 🍱 Surprise Me Feature
Explore a random molecule with 3D rendering and complete details.
![Surprise Molecule](assets/surprise_molecule.png)

---

### ⚖️ Molecule Comparison
Compare two molecules side by side — structure, properties, and info.
![Molecule Comparison](assets/comparison.png)


---

## 🧰 Tech Stack

- **[Streamlit](https://streamlit.io/)** – UI & web framework
- **[Py3Dmol](https://3dmol.csb.pitt.edu/)** – 3D molecular visualization
- **[PubChemPy](https://pubchempy.readthedocs.io/en/latest/)** – Molecule data API
- **[RDKit](https://www.rdkit.org/)** – Chemical informatics (charges, structures)
- **Matplotlib** – Graph plotting

---

## 🛠️ Setup Instructions

1. Clone the repo:

```bash
git clone https://github.com/samruddhi042/molecule-visualizer
cd molecule-visualizer
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the app:

```bash
python -m streamlit run main.py   #Run Streamlit directly via Python
```

---

## 💡 Use Cases

- 🧑‍🏫 Teaching molecular chemistry
- 🧪 Drug discovery and chemical research
- 🎓 Chemistry learning for students
- 🧠 Intuitive understanding of molecules in biology

---

## 📚 Future Scope

- 👓 AR/VR integration for immersive experience
- 📱 Mobile app development (Flutter / React Native)
- ⚛️ Predictive reactivity and bond energy tools
- 📋 User accounts and saved molecule history
- 🔬 ChEMBL/DrugBank integration

---

## 👩‍💻 Team

Made with ❤️ by:

- Samruddhi Chavan  
- Veer Gandhi  
- Tanuja Gawali  
- Sanchit Borikar  
*Under the guidance of Prof. Ketki Kshirsagar (VIT Pune)*

---

## 📜 License

MIT License – feel free to use, modify, and contribute!

---

## 🌐 Live Demo

> Coming soon – deploy on [Streamlit Cloud](https://share.streamlit.io), Hugging Face Spaces, or Render.