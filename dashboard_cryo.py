import streamlit as st
import random

# Configura la pagina
st.set_page_config(page_title="Dashboard Crioconservazione", layout="centered", page_icon="🧬")

# Dati cliniche partner
cliniche_info = {
    "/": {"ovociti": None, "successo": None},
    "Clinica Aurora": {"ovociti": 1200, "successo": 0.78},
    "BioLife Milano": {"ovociti": 950, "successo": 0.83},
    "Centro Fertilità Roma": {"ovociti": 1100, "successo": 0.76}
}

# Fasce di valutazione per ogni parametro
fasce_parametri = {
    "temperatura": {"verde": (-190.0, -185.0), "giallo": (-193.0, -190.0), "rosso": (-999.0, -193.0)},
    "ph": {"verde": (7.0, 7.2), "giallo": (6.8, 7.0), "rosso": (0.0, 6.8)},
    "salinità": {"verde": (0.5, 0.7), "giallo": (0.3, 0.5), "rosso": (0.0, 0.3)},
    "densità": {"verde": (1.26, 1.28), "giallo": (1.22, 1.26), "rosso": (0.0, 1.22)},
    "azoto": {"verde": (800, 1000), "giallo": (600, 800), "rosso": (0, 600)},
    "umidità": {"verde": (10, 30), "giallo": (30, 50), "rosso": (50, 100)},
    "pressione": {"verde": (0.9, 1.1), "giallo": (0.8, 0.9), "rosso": (0.0, 0.8)},
    "purezza": {"verde": (95, 100), "giallo": (85, 95), "rosso": (0, 85)}
}

# Genera valore con probabilità controllata
def valore_con_probabilita(tipo, bias=0.95):
    verde_min, verde_max = fasce_parametri[tipo]["verde"]
    giallo_min, giallo_max = fasce_parametri[tipo]["giallo"]
    rosso_min, rosso_max = fasce_parametri[tipo]["rosso"]

    r = random.random()
    if r < bias:
        return round(random.uniform(verde_min, verde_max), 2)
    elif r < bias + 0.04:
        return round(random.uniform(giallo_min, giallo_max), 2)
    else:
        return round(random.uniform(rosso_min, rosso_max), 2)

# Genera dati utente
def genera_dati(codice):
    random.seed(codice)
    return {
        "temperatura": valore_con_probabilita("temperatura"),
        "ph": valore_con_probabilita("ph"),
        "salinità": valore_con_probabilita("salinità"),
        "densità": valore_con_probabilita("densità"),
        "azoto": valore_con_probabilita("azoto"),
        "umidità": valore_con_probabilita("umidità"),
        "pressione": valore_con_probabilita("pressione"),
        "purezza": valore_con_probabilita("purezza")
    }

# Associa codice cliente a una clinica
def associa_clinica(codice):
    cliniche = ["Clinica Aurora", "BioLife Milano", "Centro Fertilità Roma"]
    random.seed(codice)
    return random.choice(cliniche)

# Valuta stato parametro
def valuta_colore(valore, tipo):
    soglie = fasce_parametri[tipo]
    if soglie["verde"][0] <= valore <= soglie["verde"][1]:
        return "🟢 Ottimale"
    elif soglie["giallo"][0] <= valore <= soglie["giallo"][1]:
        return "🟡 Attenzione"
    else:
        return "🔴 Pericoloso"

# Descrizione parametri
def descrizione_parametro(parametro):
    descrizioni = {
        "temperatura": "Temperatura criogenica ideale tra -190°C e -185°C.",
        "ph": "pH neutro (7.0–7.2) per stabilità biochimica.",
        "salinità": "Equilibrio osmotico tra 0.5 e 0.7 per conservazione ottimale.",
        "densità": "Densità dell’aria ideale tra 1.26 e 1.28 kg/m³.",
        "azoto": "Concentrazione di azoto liquido tra 800 e 1000 g/L per mantenere la criogenia.",
        "umidità": "Umidità interna tra 10% e 30% per evitare alterazioni chimiche.",
        "pressione": "Pressione interna stabile tra 0.9 e 1.1 atm.",
        "purezza": "Purezza dell’acqua criogenica tra 95% e 100% per garantire qualità."
    }
    return descrizioni.get(parametro, "")

# Sidebar
st.sidebar.title("🔧 Navigazione")
pagina = st.sidebar.radio("Vai a:", ["Schermata 1 - Clinica", "Schermata 2 - Dettagli"])

# Schermata 1
if pagina == "Schermata 1 - Clinica":
    st.markdown("<h1 style='text-align:center;'>🔬 Dashboard Crioconservazione Ovociti</h1>", unsafe_allow_html=True)
    st.image("medico_paziente.jpg", use_container_width=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    clinica = st.selectbox("🏥 Seleziona la Clinica Partner", list(cliniche_info.keys()))

    if clinica != "/" and clinica:
        st.markdown("<div style='background-color:#f0f8ff;padding:20px;border-radius:10px;'>", unsafe_allow_html=True)
        st.subheader("📊 Dati generici della clinica")
        st.metric("Totale ovociti conservati", cliniche_info[clinica]["ovociti"])
        st.metric("Tasso medio di successo", f"{cliniche_info[clinica]['successo'] * 100:.1f}%")
        st.markdown("</div>", unsafe_allow_html=True)

# Schermata 2
elif pagina == "Schermata 2 - Dettagli":
    st.markdown("<h1 style='text-align:center;'>📋 Dettagli Crioconservazione</h1>", unsafe_allow_html=True)
    st.image("scienziata_provetta.jpg", use_container_width=True)
    st.markdown("<hr>", unsafe_allow_html=True)

    codice = st.text_input("🔑 Inserisci il codice utente", placeholder="Codice cliente")

    if st.button("📈 Genera dettagli"):
        if not codice:
            st.warning("⚠️ Inserisci un codice utente valido.")
        else:
            clinica_assoc = associa_clinica(codice)
            st.success(f"Codice associato a: **{clinica_assoc}**")

            dati = genera_dati(codice)
            for parametro, valore in dati.items():
                stato = valuta_colore(valore, parametro)
                colore = {"🔴 Pericoloso": "red", "🟡 Attenzione": "orange", "🟢 Ottimale": "green"}[stato]

                st.markdown(f"<div style='background-color:#f9f9f9;padding:15px;border-radius:10px;margin-bottom:10px;'>", unsafe_allow_html=True)
                st.markdown(f"<h4>{parametro.capitalize()}</h4>", unsafe_allow_html=True)
                st.markdown(f"<b>Valore rilevato:</b> {valore} → <span style='color:{colore}'>{stato}</span>", unsafe_allow_html=True)
                st.markdown(f"<i>{descrizione_parametro(parametro)}</i>", unsafe_allow_html=True)
                st.progress(min(1.0, abs(valore) / 10))
                st.markdown("</div>", unsafe_allow_html=True)
