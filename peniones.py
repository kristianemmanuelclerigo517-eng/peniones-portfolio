
import streamlit as st
from pathlib import Path

# ---------------- PAGE SETTINGS ----------------

st.set_page_config(
    page_title="Jea Mae Peniones | Portfolio",
    page_icon="✦",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

def show_image(filename, caption=None):
    image_path = IMAGE_DIR / filename

    if image_path.exists():
        st.image(str(image_path), caption=caption, use_container_width=True)
    else:
        st.warning(f"Missing image: images/{filename}")

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@400;500;600;700&family=Space+Mono&display=swap');

.stApp {
    background: #F5F0E8;
    color: #302720;
}

.block-container {
    max-width: 1200px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 {
    font-family: 'DM Serif Display', serif !important;
    color: #302720 !important;
}

h1 {
    font-size: 3.8rem !important;
}

h2 {
    font-size: 2.7rem !important;
}

p {
    color: #74675D;
    line-height: 1.85;
}

.magazine-top {
    border-top: 5px solid #A64F35;
    border-bottom: 1px solid #D9CFC1;
    padding: 12px 0;
    margin-bottom: 20px;
}

.magazine-title {
    font-family: 'DM Serif Display', serif;
    font-size: 27px;
    color: #302720;
    letter-spacing: 1px;
}

.eyebrow {
    font-family: 'Space Mono', monospace;
    color: #A64F35;
    font-size: 12px;
    letter-spacing: 2px;
}

.hero {
    background: #E7D8C7;
    padding: 48px;
    border-radius: 4px;
}

.hero h1 {
    font-size: 4.1rem !important;
    line-height: 1.05;
}

.hero p {
    max-width: 570px;
}

.dark-panel {
    background: #302720;
    color: #F5F0E8;
    padding: 35px;
    border-radius: 4px;
}

.dark-panel h2, .dark-panel h3 {
    color: #F5F0E8 !important;
}

.dark-panel p {
    color: #D9CFC1;
}

.feature-card {
    background: #EAE1D5;
    padding: 25px;
    border-bottom: 4px solid #A64F35;
    min-height: 175px;
}

.feature-card h3 {
    font-size: 25px;
}

.number {
    font-family: 'Space Mono', monospace;
    color: #A64F35;
    font-size: 13px;
    letter-spacing: 2px;
}

.blueprint {
    background: #263D4B;
    color: #F4EEE2;
    padding: 35px;
    border-radius: 4px;
    border: 1px solid #56717D;
}

.blueprint h2, .blueprint h3 {
    color: #F4EEE2 !important;
}

.blueprint p {
    color: #D5E0E2;
}

div[data-testid="stRadio"] > div {
    gap: 8px;
}

div[data-testid="stRadio"] label {
    background: #EAE1D5;
    padding: 9px 14px;
    border-radius: 3px;
}

div[data-testid="stRadio"] label:hover {
    background: #DDCBBB;
}

hr {
    border-color: #D9CFC1;
}

</style>
""", unsafe_allow_html=True)

# ---------------- MAGAZINE HEADER ----------------

left, right = st.columns([2, 1])

with left:
    st.markdown(
        '<div class="magazine-title">THE SUNDAY EDIT.</div>',
        unsafe_allow_html=True
    )

with right:
    st.markdown(
        '<p style="text-align:right;" class="eyebrow">A PERSONAL PORTFOLIO · 2026</p>',
        unsafe_allow_html=True
    )

st.markdown('<div class="magazine-top"></div>', unsafe_allow_html=True)

# ---------------- NAVIGATION ----------------

page = st.radio(
    "Explore the portfolio",
    [
        "Cover",
        "About",
        "Education",
        "Cooking",
        "Movies",
        "Engineering"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

st.divider()

# ---------------- COVER PAGE ----------------

if page == "Cover":

    left, right = st.columns([1.2, 0.9], gap="large")

    with left:
        st.markdown("""
        <div class="hero">
            <p class="eyebrow">ISSUE NO. 01 / GET TO KNOW ME</p>
            <h1>Jea Mae<br>Peniones.</h1>
            <br>
            <p>
                Welcome to my personal space — a collection of
                my interests, experiences, educational journey,
                and the things that make every day meaningful.
            </p>
            <br>
            <p class="eyebrow">LIFESTYLE · CREATIVITY · ENGINEERING</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        show_image("profile.jpg")

    st.write("")
    st.markdown('<p class="eyebrow">INSIDE THIS EDITION</p>',
                unsafe_allow_html=True)

    a, b, c = st.columns(3)

    with a:
        st.markdown("""
        <div class="feature-card">
            <p class="number">01 / KITCHEN</p>
            <h3>Cooking</h3>
            <p>Creativity and discovery through food.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="feature-card">
            <p class="number">02 / SCREEN</p>
            <h3>Movies</h3>
            <p>Stories, imagination, and entertainment.</p>
        </div>
        """, unsafe_allow_html=True)

    with c:
        st.markdown("""
        <div class="feature-card">
            <p class="number">03 / FUTURE</p>
            <h3>Engineering</h3>
            <p>Learning, innovation, and problem-solving.</p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.markdown("""
    <div class="dark-panel">
        <p class="eyebrow">A NOTE TO MYSELF</p>
        <h2>Make every chapter count.</h2>
        <p>
            Life is a continuous process of learning and discovering.
            Every experience brings something new to understand
            and appreciate.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- ABOUT PAGE ----------------

elif page == "About":

    st.markdown('<p class="eyebrow">FEATURE 01 / PERSONAL PROFILE</p>',
                unsafe_allow_html=True)
    st.title("Behind the name.")

    left, right = st.columns([1, 1.2], gap="large")

    with left:
        show_image("profile.jpg")

    with right:
        st.subheader("Jea Mae Peniones")

        st.write("""
        I am someone who appreciates creativity, entertainment,
        and learning new things. I enjoy spending time exploring
        my interests, especially cooking and watching movies.

        I believe that our hobbies can tell a lot about our
        personality. They give us opportunities to express ourselves,
        discover new experiences, and enjoy the little things in life.
        """)

        st.markdown("""
        <div class="feature-card">
            <p class="number">PERSONAL PHILOSOPHY</p>
            <h3>Stay curious. Keep learning.</h3>
            <p>Every day is an opportunity to become better.</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- EDUCATION PAGE ----------------

elif page == "Education":

    st.markdown('<p class="eyebrow">FEATURE 02 / EDUCATION</p>',
                unsafe_allow_html=True)
    st.title("The learning journey.")

    st.write("""
    Education is an important part of personal development.
    Each stage helps build knowledge, confidence, and skills
    for future opportunities.
    """)

    st.write("")

    st.markdown("""
    <div class="feature-card">
        <p class="number">01 / COLLEGE</p>
        <h3>North Eastern Mindanao State University</h3>
        <p>NEMSU</p>
        <p>Bachelor of Science in Mechanical Engineering</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    show_image("engineering.jpg")

    st.markdown("""
    <div class="dark-panel">
        <p class="eyebrow">LOOKING FORWARD</p>
        <h2>Knowledge today, possibilities tomorrow.</h2>
        <p>
            My academic journey is an opportunity to develop
            new abilities, strengthen my understanding, and
            prepare for future challenges.
        </p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- COOKING PAGE ----------------

elif page == "Cooking":

    st.markdown('<p class="eyebrow">FEATURE 03 / FOOD & CREATIVITY</p>',
                unsafe_allow_html=True)
    st.title("A taste of creativity.")

    left, right = st.columns([1, 1], gap="large")

    with left:
        show_image("cooking.jpg")

    with right:
        st.subheader("Cooking as an experience.")

        st.write("""
        Cooking is more than simply preparing food. It is an
        opportunity to experiment with ingredients, explore
        different flavors, and create something enjoyable.

        I appreciate how cooking combines creativity and patience.
        It can turn ordinary ingredients into something special
        while making everyday moments more memorable.
        """)

    st.divider()

    st.markdown('<p class="eyebrow">WHAT MAKES COOKING SPECIAL</p>',
                unsafe_allow_html=True)

    x, y, z = st.columns(3)

    with x:
        st.markdown("### Creativity")
        st.write("Trying ideas and discovering different ways to prepare food.")

    with y:
        st.markdown("### Patience")
        st.write("Learning that good results often require time and effort.")

    with z:
        st.markdown("### Enjoyment")
        st.write("Finding happiness in preparing and sharing meals.")


# ---------------- MOVIES PAGE ----------------

elif page == "Movies":

    st.markdown('<p class="eyebrow">FEATURE 04 / FILM & ENTERTAINMENT</p>',
                unsafe_allow_html=True)
    st.title("Stories beyond the screen.")

    show_image("movies.jpg")

    st.write("")

    left, right = st.columns(2, gap="large")

    with left:
        st.subheader("A world of imagination.")

        st.write("""
        Watching movies is an enjoyable way to relax and experience
        different kinds of stories. Films can introduce new worlds,
        memorable characters, and situations that make us laugh,
        think, or feel inspired.
        """)

    with right:
        st.subheader("More than entertainment.")

        st.write("""
        Every movie offers a different experience. Some provide
        excitement, others share meaningful lessons, and many
        allow us to see life from another perspective.
        """)

    st.markdown("""
    <div class="dark-panel">
        <p class="eyebrow">MY MOVIE MOMENT</p>
        <h2>One screen. A thousand different stories.</h2>
        <p>Sometimes, the best way to unwind is to enjoy a good film.</p>
    </div>
    """, unsafe_allow_html=True)


# ---------------- ENGINEERING PAGE ----------------

elif page == "Engineering":

    st.markdown('<p class="eyebrow">FEATURE 05 / SCIENCE & TECHNOLOGY</p>',
                unsafe_allow_html=True)
    st.title("The engineering mindset.")

    st.markdown("""
    <div class="blueprint">
        <p class="eyebrow">FIELD OF STUDY / MECHANICAL ENGINEERING</p>
        <h2>Understanding how things work.</h2>
        <p>
            Mechanical Engineering applies mathematics, science,
            design, and technology to develop and improve machines,
            systems, and useful solutions to real-world problems.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    show_image("engineering.jpg")

    st.subheader("Building knowledge for the future.")

    st.write("""
    Studying Mechanical Engineering provides opportunities to
    understand mechanical systems, explore technical designs,
    and develop practical problem-solving skills.

    It encourages curiosity, critical thinking, creativity,
    and the ability to turn ideas into useful solutions.
    """)

    st.divider()

    st.markdown('<p class="eyebrow">CORE AREAS OF MECHANICAL ENGINEERING</p>',
                unsafe_allow_html=True)

    a, b = st.columns(2)

    with a:
        st.markdown("""
        <div class="feature-card">
            <p class="number">01 / DESIGN</p>
            <h3>Engineering Design</h3>
            <p>Creating and improving products, machines, and mechanical components.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="feature-card">
            <p class="number">02 / ENERGY</p>
            <h3>Thermal Systems</h3>
            <p>Understanding heat, energy, and how they affect mechanical systems.</p>
        </div>
        """, unsafe_allow_html=True)

    with b:
        st.markdown("""
        <div class="feature-card">
            <p class="number">03 / MOTION</p>
            <h3>Mechanics</h3>
            <p>Studying forces, movement, and the behavior of physical systems.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="feature-card">
            <p class="number">04 / INNOVATION</p>
            <h3>Technology</h3>
            <p>Exploring new ideas and technologies that can improve everyday life.</p>
        </div>
        """, unsafe_allow_html=True)


# ---------------- FOOTER ----------------

st.divider()

st.markdown("""
<p style="text-align:center; font-family:'Space Mono', monospace;
color:#A64F35; font-size:11px; letter-spacing:2px;">
THE SUNDAY EDIT. · JEA MAE PENIONES · 2026
</p>
""", unsafe_allow_html=True)
