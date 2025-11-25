import streamlit as st
from managers import TournamentManager


def page_tournament_info(manager: TournamentManager):
    st.header("🏆 Tournament Info")

    name = st.text_input("Tournament Name", value=manager.tournament.name)
    desc = st.text_area("Description", value=manager.tournament.description)

    if st.button("Save Tournament Info"):
        manager.tournament.name = name
        manager.tournament.description = desc
        manager.save_to_file()
        st.success("Tournament info saved.")
