import os
import requests
import streamlit as st
from gtts import gTTS
from PIL import Image

# Configurazione della pagina Streamlit
st.set_page_config(page_title="Taurus Video Generator", page_icon="🎥", layout="centered")

st.title("🎥 Generatore Video Promozionali")
st.subheader("Taurus Agency — I Numeri Uno di Star Maker")
st.write("Crea contenuti verticali (9:16) per i tuoi Stati WhatsApp e per il Blog a costo zero.")

# 1. SELEZIONE DELLA LINGUA
lingua = st.selectbox("1. Scegli la lingua del video:", [
    "Italiano", 
    "Francese (Francia)", 
    "Inglese (USA)", 
    "Tedesco"
])

mappa_lingue = {
    "Italiano": "it",
    "Francese (Francia)": "fr",
    "Inglese (USA)": "en",
    "Tedesco": "de"
}

# Testo predefinito in base alla lingua per velocizzare il lavoro
testo_default = (
    "Ciao da Taurus! Oggi è finalmente disponibile il moltiplicatore di ricarica ufficiale! "
    "Carica oggi con noi, i numeri uno di Star Maker, per ricevere subito il tuo bonus extra. "
    "Contattami subito su WhatsApp per tutti i dettagli e per ricevere il video tutorial completo!"
) if lingua == "Italiano" else ""

# 2. INSERIMENTO TESTO
testo_utente = st.text_area("2. Incolla qui il testo che la voce deve pronunciare:", value=testo_default, height=150)

# 3. CARICAMENTO VOLANTINO DEL GIORNO
st.write("3. Componenti della promozione:")
file_logo = st.file_uploader("Carica il logo o volantino di oggi (es. Monete in arrivo, Tesoro Magico...):", type=["png", "jpg", "jpeg"])

# 4. BOTTONE DI GENERAZIONE
if st.button("🚀 Genera Contenuto Perfetto (€0)"):
    if not testo_utente:
        st.error("Inserisci prima il testo della promozione!")
    elif not file_logo:
        st.error("Carica il logo o il banner della promozione del giorno!")
    else:
        with st.spinner("Elaborazione della voce ufficiale e della grafica... Attendi..."):
            try:
                # Generazione Audio con Google TTS
                codice_lingua = mappa_lingue[lingua]
                tts = gTTS(text=testo_utente, lang=codice_lingua, slow=False)
                audio_path = "voce_taurus.mp3"
                tts.save(audio_path)
                
                # Scaricamento sfondo fisso dell'ufficio Taurus Agency
                url_ufficio = "https://images.unsplash.com/photo-1497366216548-37526070297c?q=80&w=1080&auto=format&fit=crop"
                sfondo_path = "ufficio_temp.png"
                
                response = requests.get(url_ufficio)
                with open(sfondo_path, "wb") as f:
                    f.write(response.content)
                    
                img_sfondo = Image.open(sfondo_path)
                img_sfondo = img_sfondo.resize((1080, 1920), Image.Resampling.LANCZOS)
                
                # Elaborazione e centratura del volantino caricato
                img_logo = Image.open(file_logo)
                larghezza_target = 900
                proporzione = l_target / float(img_logo.size[0]) if 'l_target' in locals() else 900 / float(img_logo.size[0])
                altezza_h = int((float(img_logo.size[1]) * float(proporzione)))
                img_logo_ridimensionato = img_logo.resize((larghezza_target, altezza_h), Image.Resampling.LANCZOS)
                
                pos_x = (1080 - l_target) // 2 if 'l_target' in locals() else (1080 - l_target) // 2
                pos_x = (1080 - l_target) // 2 if 'l_target' in locals() else (1080 - larghezza_target) // 2
                pos_y = (1920 - altezza_h) // 2
                
                # Incolla sopra l'ufficio
                img_sfondo.paste(img_logo_ridimensionato, (pos_x, pos_y), img_logo_ridimensionato.convert("RGBA") if img_logo_ridimensionato.mode == "RGBA" else None)
                
                img_finale_path = "grafica_taurus_completa.png"
                img_sfondo.save(img_finale_path)
                
                # MOSTRA I RISULTATI SULL'IPAD
                st.success("✨ Contenuto Taurus Agency creato con successo!")
                
                # Anteprima visiva 9:16
                st.image(img_finale_path, caption="Anteprima Stato WhatsApp (9:16)", width=320)
                
                # File Audio pronto
                st.write("🎙️ Traccia vocale ufficiale generata:")
                with open(audio_path, "rb") as file_audio:
                    st.audio(file_audio, format="audio/mp3")
                    st.download_button(
                        label="📥 Scarica Voce Promozionale (MP3)",
                        data=file_audio,
                        file_name=f"voce_taurus_{codice_lingua}.mp3",
                        mime="audio/mp3"
                    )
                
                # File Grafica pronto
                with open(img_finale_path, "rb") as file_img:
                    st.download_button(
                        label="📥 Scarica Grafica Ufficio Personalizzata (PNG)",
                        data=file_img,
                        file_name=f"grafica_taurus_{codice_lingua}.png",
                        mime="image/png"
                    )
                    
                # Pulizia file temporanei sul server
                if os.path.exists(audio_path): os.remove(audio_path)
                if os.path.exists(sfondo_path): os.remove(sfondo_path)
                if os.path.exists(img_finale_path): os.remove(img_finale_path)
                
            except Exception as e:
                st.error(f"Errore tecnico durante la generazione: {e}")

