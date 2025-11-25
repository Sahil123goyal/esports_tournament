import streamlit as st
from managers import TournamentManager


def page_leaderboard_stats(manager: TournamentManager):
    st.header("📊 Leaderboard & Stats")

    leaderboard_df = manager.get_leaderboard_df()
    matches_df = manager.get_matches_df()

    st.subheader("Leaderboard")
    if leaderboard_df.empty:
        st.write("No results yet.")
    else:
        st.dataframe(leaderboard_df)

        st.subheader("Points Bar Chart")
        st.bar_chart(leaderboard_df.set_index("Team")["Points"])

        st.subheader("Wins Line Chart")
        st.line_chart(leaderboard_df.set_index("Team")["Wins"])

    st.subheader("All Matches Overview")
    if not matches_df.empty:
        st.dataframe(matches_df)
    else:
        st.write("No matches available.")

    st.subheader("🏅 Team Achievements (Badges)")
    if manager.achievements.badges:
        for team_name, badges in manager.achievements.badges.items():
            st.write(f"**{team_name}**: {', '.join(badges)}")
    else:
        st.write("No badges awarded yet.")
