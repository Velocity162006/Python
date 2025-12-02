import streamlit as st

st.set_page_config(page_title="Mini Netflix Demo", layout="wide")

# --- HEADER ---
st.markdown("<h1 style='text-align:center;'>🎬 Mini Netflix Demo</h1>", unsafe_allow_html=True)
st.write("A simple Streamlit mockup inspired by Netflix’s layout.")


# --- SIDEBAR ---
st.sidebar.title("Menu")
option = st.sidebar.radio("Browse", ["Home", "Trending", "My List"])


# --- SAMPLE MOVIE DATA ---
movies = [
    {"title": "Stranger Things", "thumb": "https://placehold.co/250x140?text=Stranger+Things"},
    {"title": "Wednesday", "thumb": "https://placehold.co/250x140?text=Wednesday"},
    {"title": "The Witcher", "thumb": "https://placehold.co/250x140?text=The+Witcher"},
    {"title": "Money Heist", "thumb": "https://placehold.co/250x140?text=Money+Heist"},
    {"title": "Narcos", "thumb": "https://placehold.co/250x140?text=Narcos"},
    {"title": "Dark", "thumb": "https://placehold.co/250x140?text=Dark"},
]


# --- MOVIE ROW ---
def movie_row(title):
    st.markdown(f"### {title}")
    cols = st.columns(3)

    for i, col in enumerate(cols):
        if i < len(movies):
            with col:
                st.image(movies[i]["thumb"])
                st.caption(movies[i]["title"])


# --- MAIN PAGE CONTENT ---
if option == "Home":
    movie_row("Popular on Netflix")
    movie_row("Continue Watching")
    movie_row("Top Picks for You")

elif option == "Trending":
    movie_row("Trending Now")

elif option == "My List":
    st.write("⭐ Your saved shows will appear here.")


# --- FOOTER ---
st.markdown("---")
st.markdown(
    "<p style='text-align:center; color:gray;'>This is a simple Streamlit demo (not affiliated with Netflix).</p>",
    unsafe_allow_html=True,
)
