import streamlit as st
import data_manager

# Set page configuration
st.set_page_config(page_title="EduGame SD", page_icon="🎓", layout="centered")

def init_session_state():
    if "current_page" not in st.session_state:
        st.session_state.current_page = "home"
    if "subject" not in st.session_state:
        st.session_state.subject = ""
    if "level" not in st.session_state:
        st.session_state.level = ""
    if "questions" not in st.session_state:
        st.session_state.questions = []
    if "current_question_index" not in st.session_state:
        st.session_state.current_question_index = 0
    if "score" not in st.session_state:
        st.session_state.score = 0
    if "show_explanation" not in st.session_state:
        st.session_state.show_explanation = False
    if "selected_answer" not in st.session_state:
        st.session_state.selected_answer = None
    if "answered" not in st.session_state:
        st.session_state.answered = {}
    if "played_sounds" not in st.session_state:
        st.session_state.played_sounds = set()
    if "lives" not in st.session_state:
        st.session_state.lives = 10

init_session_state()

def restart_game():
    st.session_state.current_page = "home"
    st.session_state.subject = ""
    st.session_state.level = ""
    st.session_state.questions = []
    st.session_state.current_question_index = 0
    st.session_state.score = 0
    st.session_state.show_explanation = False
    st.session_state.selected_answer = None
    st.session_state.answered = {}
    st.session_state.played_sounds = set()
    st.session_state.lives = 10

# --- Custom CSS for Styling ---
def local_css():
    st.markdown("""
    <style>
    .big-font {
        font-size: 32px !important;
        font-weight: 800;
        color: #1E3A8A;
    }
    .question-box {
        background-color: #1E3A8A;
        color: #FFFFFF;
        padding: 25px;
        border-radius: 12px;
        margin-bottom: 25px;
        border: 4px solid #3B82F6;
        box-shadow: 0 6px 10px rgba(0, 0, 0, 0.15);
    }
    .question-box h3 {
        color: #FFFFFF !important;
        margin-top: 0;
        margin-bottom: 0;
        line-height: 1.4;
    }
    /* Gaya Tombol Jawaban (Secondary) tetap besar dan kontras */
    div.stButton > button[kind="secondary"] {
        width: 100%;
        border-radius: 10px;
        min-height: 60px;
        font-size: 20px;
        font-weight: bold;
        background-color: #F8FAFC !important; /* Latar tombol terang */
        color: #1E3A8A !important; /* Font biru gelap */
        border: 3px solid #1E3A8A !important;
        transition: all 0.3s ease-in-out;
        white-space: pre-wrap;
    }
    div.stButton > button[kind="secondary"]:hover {
        transform: translateY(-3px);
        background-color: #DBEAFE !important;
        border-color: #2563EB !important;
        color: #2563EB !important;
        box-shadow: 0 4px 6px rgba(37, 99, 235, 0.2);
    }
    /* Gaya Navigasi Prev/Next (◀ dan ▶) yang berada di dalam kolom st.columns */
    div[data-testid="stColumn"] div.stButton > button, div[data-testid="column"] div.stButton > button {
        border-radius: 6px !important;
        min-height: 25px !important;
        height: 35px !important;
        padding: 0 !important;
        margin: 0 !important;
        font-size: 16px !important;
        color: #1E3A8A !important;
        border: 2px solid #1E3A8A !important;
        background-color: transparent !important;
        line-height: normal !important;
        transition: all 0.2s ease;
    }
    div[data-testid="stColumn"] div.stButton > button:hover, div[data-testid="column"] div.stButton > button:hover {
        background-color: #1E3A8A !important;
        color: #FFFFFF !important;
        transform: scale(1.1);
    }
    
    /* Tombol Utama Lainnya (Mulai Baru & Lihat Nilai Akhir) */
    div.stButton > button[kind="primary"]:not(div[data-testid="stColumn"] button):not(div[data-testid="column"] button) {
        border-radius: 8px !important;
        min-height: 48px !important;
        font-size: 16px !important;
        font-weight: 600 !important;
        border: none !important;
        background-color: #3B82F6 !important;
        color: #FFFFFF !important;
    }
    .correct-msg {
        color: #065F46;
        font-weight: bold;
        font-size: 22px;
        background-color: #D1FAE5;
        padding: 15px;
        border-radius: 10px;
        border-left: 6px solid #10B981;
    }
    .wrong-msg {
        color: #991B1B;
        font-weight: bold;
        font-size: 22px;
        background-color: #FEE2E2;
        padding: 15px;
        border-radius: 10px;
        border-left: 6px solid #EF4444;
    }
    
    /* Paksa navigasi (Prev/Next) agar tetap satu baris di HP (tidak tertumpuk) */
    div[data-testid="stHorizontalBlock"]:has(.nav-soal) {
        display: flex !important;
        flex-direction: row !important;
        flex-wrap: nowrap !important;
        align-items: center !important;
        justify-content: center !important;
        gap: 5px !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.nav-soal) > div[data-testid="stColumn"] {
        flex: 0 1 auto !important;
        min-width: 0 !important;
        width: auto !important;
    }
    div[data-testid="stHorizontalBlock"]:has(.nav-soal) > div[data-testid="stColumn"]:nth-child(2) {
        flex: 1 1 auto !important; /* Biarkan teks Soal mengembang */
    }
    </style>
    """, unsafe_allow_html=True)

import base64
import streamlit.components.v1 as components

def play_sound(mp3_path):
    try:
        with open(mp3_path, "rb") as f:
            data = f.read()
        b64 = base64.b64encode(data).decode()
        
        # Mainkan Audio dari Base64 via Javascript
        # File mp3 dibagi jadi 4 bagian, dipilih secara acak.
        html_string = f"""
        <script>
        const audio = new Audio("data:audio/mp3;base64,{b64}");
        audio.addEventListener('loadedmetadata', function() {{
            let pieceDuration = audio.duration / 4;
            let randomIndex = Math.floor(Math.random() * 4);
            audio.currentTime = randomIndex * pieceDuration;
            
            let playPromise = audio.play();
            if (playPromise !== undefined) {{
                playPromise.then(_ => {{
                    setTimeout(() => {{
                        audio.pause();
                    }}, pieceDuration * 1000);
                }}).catch(error => {{
                    console.error("Audio playback prevented:", error);
                }});
            }}
        }});
        </script>
        """
        components.html(html_string, height=0, width=0)
    except Exception as e:
        pass

local_css()

# --- Sidebar ---
with st.sidebar:
    st.subheader("⚙️ Pengaturan Permainan")
    
    subj_index = 0
    if st.session_state.subject == "English":
        subj_index = 1
        
    selected_subject = st.selectbox("📚 Mata Pelajaran:", ["Math", "English"], index=subj_index)
    
    levels_list = ["Kelas 1-2", "Kelas 3-4", "Kelas 5-6"]
    level_map = {"Kelas 1-2": "sd12", "Kelas 3-4": "sd34", "Kelas 5-6": "sd56"}
    reverse_level_map = {"sd12": 0, "sd34": 1, "sd56": 2}
    
    lvl_index = reverse_level_map.get(st.session_state.level, 0)
    selected_level_raw = st.selectbox("🎓 Kelas:", levels_list, index=lvl_index)
    
    st.write("---")
    if st.button("🚀 Mulai Baru", type="primary", use_container_width=True):
        with st.spinner("Memuat soal..."):
            level_code = level_map[selected_level_raw]
            questions = data_manager.load_data(selected_subject, level_code)
            
            if questions:
                st.session_state.subject = selected_subject
                st.session_state.level = level_code
                st.session_state.questions = questions
                st.session_state.current_question_index = 0
                st.session_state.score = 0
                st.session_state.current_page = "game"
                st.session_state.show_explanation = False
                st.session_state.selected_answer = None
                st.session_state.answered = {}
                st.session_state.played_sounds = set()
                st.session_state.lives = 10
                st.rerun()
            else:
                st.error("Gagal memuat soal. Pastikan koneksi internet.")

# --- Page: Home ---
if st.session_state.current_page == "home":
    st.markdown("<p class='big-font' style='text-align: center;'>🎓 Selamat Datang di EduGame SD! 🎓</p>", unsafe_allow_html=True)
    st.write("---")
    st.info("👈 Silakan atur **Mata Pelajaran** dan **Kelas** melalui menu di sebelah kiri, lalu klik **Mulai Baru** untuk bermain!")
    st.image(r"C:\Users\user\.gemini\antigravity\brain\7d3ab0c9-a5fb-46bb-b4b3-eb19cc1d938c\islamic_kids_studying_1773991126920.png", use_container_width=True)

# --- Page: Game ---
elif st.session_state.current_page == "game":
    questions = st.session_state.questions
    q_index = st.session_state.current_question_index
    total_q = len(questions)
    
    # Header Responsive (Flexbox, No Stacking on Mobile)
    st.markdown(f"""
    <div style='display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #E2E8F0; padding-bottom: 10px; margin-bottom: 15px;'>
        <div style='font-size: 20px; font-weight: 800; color: #1E3A8A;'>📚 {st.session_state.subject} | {st.session_state.level.upper()}</div>
        <div style='display: flex; gap: 15px; align-items: center;'>
            <div style='font-size: 20px; font-weight: 800; color: #EF4444;'>❤️ {st.session_state.lives}</div>
            <div style='font-size: 20px; font-weight: 800; color: #F59E0B;'>⭐ {st.session_state.score}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.progress((q_index) / total_q)
    
    # Teks "Soal X dari Total" dan Tombol Prev/Next (Diproteksi Class .nav-soal agar tidak stacking di layar HP)
    st.write("")
    col_prev, col_text, col_next = st.columns([1, 4, 1])
    with col_prev:
        if st.button("◀", disabled=(q_index == 0), key=f"prev_{q_index}", use_container_width=True, type="primary"):
            st.session_state.current_question_index -= 1
            st.rerun()
    with col_text:
        st.markdown(f"<div class='nav-soal' style='text-align: center; margin: 0; color: #1E3A8A; font-weight: bold; font-size: 18px;'>Soal {q_index + 1} dari {total_q}</div>", unsafe_allow_html=True)
    with col_next:
        if st.button("▶", disabled=(q_index == total_q - 1 or st.session_state.lives <= 0), key=f"next_{q_index}", use_container_width=True, type="primary"):
            st.session_state.current_question_index += 1
            st.rerun()
    st.write("")
            
    current_q = questions[q_index]
    
    st.markdown(f"<div class='question-box'><h3>{current_q['question']}</h3></div>", unsafe_allow_html=True)
    
    # Show Hint if available
    if current_q.get("hint"):
        with st.expander("💡 Petunjuk (Hint)"):
            st.write(current_q["hint"])
            
    has_answered = q_index in st.session_state.answered
    
    # Display Options or Explanation
    if not has_answered:
        # Show buttons for options
        options = current_q["options"]
        for opt_key, opt_val in options.items():
            if st.button(f"{opt_key}. {opt_val}", key=f"opt_{q_index}_{opt_key}", use_container_width=True):
                st.session_state.answered[q_index] = opt_key
                
                # Check Answer and update score
                if opt_key == current_q["answer"]:
                    st.session_state.score += 10 # 10 points per question
                
                st.rerun()
    else:
        # Show result of current question
        selected = st.session_state.answered[q_index]
        correct = current_q["answer"]
        
        # Mainkan efek suara HANYA satu kali per soal
        if q_index not in st.session_state.played_sounds:
            if selected == correct:
                play_sound("c:/STR_SD/asset/ok.mp3")
            else:
                play_sound("c:/STR_SD/asset/fail.mp3")
                if st.session_state.lives > 0:
                    st.session_state.lives -= 1
            st.session_state.played_sounds.add(q_index)
        
        if selected == correct:
            st.warning("🎉 Wah, Jawabanmu BENAR!")
            st.success(f"Jawaban: {correct}. {current_q['options'].get(correct, '')}")
        else:
            st.error("❌ Yah, sayangnya jawabanmu kurang tepat.")
            st.warning(f"Jawaban yang benar adalah: {correct}. {current_q['options'].get(correct, '')}")
            
        if current_q.get("explanation"):
            st.info(f"**Penjelasan:** {current_q['explanation']}")
            
        # Finish button if it's the last question or Game Over
        st.write("---")
        if q_index == total_q - 1 or st.session_state.lives <= 0:
            btn_text = "Lihat Nilai Akhir 🏆" if st.session_state.lives > 0 else "Nyawa Habis! Lihat Nilai 💔"
            if st.button(btn_text, type="primary", use_container_width=True):
                st.session_state.current_page = "score"
                st.rerun()

# --- Page: Score ---
elif st.session_state.current_page == "score":
    st.balloons()
    st.markdown("<p class='big-font' style='text-align: center;'>🏆 Permainan Selesai! 🏆</p>", unsafe_allow_html=True)
    
    total_q = len(st.session_state.questions)
    max_score = total_q * 10
    final_score = st.session_state.score
    
    st.write("---")
    st.markdown(f"<h2 style='text-align: center;'>Total Skormu: {final_score} / {max_score}</h2>", unsafe_allow_html=True)
    
    if final_score == max_score:
        st.success("Luar biasa! Kamu menjawab semuanya dengan benar! 🌟")
    elif final_score >= max_score * 0.7:
        st.info("Bagus sekali! Kamu sudah sangat pintar! 👍")
    else:
        st.warning("Terus semangat belajar ya, kamu pasti bisa lebih baik lagi! 💪")
        
    st.write("---")
    if st.button("🔄 Main Lagi", type="primary", use_container_width=True):
        restart_game()
        st.rerun()
