import streamlit as st
from datetime import date, datetime
from managers import TournamentManager


def page_schedule_matches(manager: TournamentManager):
    st.header("📅 Schedule Matches")

    team_names = list(manager.tournament.teams.keys())
    if len(team_names) < 2:
        st.info("You need at least 2 teams to schedule a match.")
        return

    col1, col2 = st.columns(2)
    with col1:
        team1 = st.selectbox("Team 1", team_names, key="match_team1")
    with col2:
        team2 = st.selectbox("Team 2", [t for t in team_names if t != team1], key="match_team2")

    match_date = st.date_input("Match Date", value=date.today())
    match_time = st.time_input("Match Time", value=datetime.now().time())
    venue_name = st.text_input("Venue Name (e.g., Arena X or Discord)")
    is_online = st.radio("Match Type", ["Online", "Offline"]) == "Online"

    if st.button("Schedule Match"):
        if team1 == team2:
            st.warning("Team 1 and Team 2 must be different.")
        else:
            manager.schedule_match(
                team1=team1,
                team2=team2,
                match_date=match_date,
                match_time=match_time,
                venue_name=venue_name.strip() or ("Online Server" if is_online else "Offline Venue"),
                is_online=is_online,
            )
            manager.save_to_file()
            st.success("Match scheduled successfully.")

    st.subheader("All Scheduled Matches")
    matches_df = manager.get_matches_df()
    if not matches_df.empty:
        st.dataframe(matches_df)
    else:
        st.write("No matches scheduled yet.")
