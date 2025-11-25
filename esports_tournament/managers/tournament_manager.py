import json
import os
from dataclasses import asdict
from datetime import date, time
from typing import List, Dict, Optional

import pandas as pd

from models import Player, Team, Match, Tournament, FanVote, MiniGames, Achievements


class Leaderboard:
    @staticmethod
    def update_after_match(tournament: Tournament, match: Match):
        if not match.is_played:
            return

        team1 = tournament.get_team(match.team1)
        team2 = tournament.get_team(match.team2)
        if not team1 or not team2:
            return

        if match.winner == team1.name:
            team1.wins += 1
            team1.points += 3
            team2.losses += 1
        elif match.winner == team2.name:
            team2.wins += 1
            team2.points += 3
            team1.losses += 1
        # draw handling can be added if needed

    @staticmethod
    def get_standings(tournament: Tournament) -> List[Team]:
        return sorted(
            tournament.teams.values(),
            key=lambda t: (t.points, t.wins, -t.losses),
            reverse=True,
        )


class TournamentManager:
    def __init__(self, name: str = "My E-Sports Tournament",
                 description: str = "",
                 data_file: str = "esports_tournament_data.json"):
        self.tournament = Tournament(name=name, description=description)
        self.data_file = data_file

        # Fun modules
        self.fanvote = FanVote()
        self.minigames = MiniGames()
        self.achievements = Achievements()

    # ---------- Team & Player Management ---------- #
    def add_team(self, team_name: str):
        if team_name and team_name not in self.tournament.teams:
            self.tournament.add_team(Team(name=team_name))

    def add_player_to_team(self, team_name: str, player_name: str, ign: str, role: str):
        team = self.tournament.get_team(team_name)
        if not team:
            return
        player = Player(name=player_name, ign=ign, role=role, team_name=team_name)
        team.add_player(player)

    # ---------- Match Management ---------- #
    def schedule_match(
        self,
        team1: str,
        team2: str,
        match_date: date,
        match_time: time,
        venue_name: str,
        is_online: bool,
    ):
        match_id = self.tournament.get_next_match_id()
        match = Match(
            match_id=match_id,
            team1=team1,
            team2=team2,
            match_date=match_date,
            match_time=match_time,
            venue_name=venue_name,
            is_online=is_online,
        )
        self.tournament.add_match(match)

    def record_match_result(self, match_id: int, score_team1: int, score_team2: int):
        match = self.tournament.matches.get(match_id)
        if not match:
            return

        match.score_team1 = score_team1
        match.score_team2 = score_team2

        if score_team1 > score_team2:
            match.winner = match.team1
        elif score_team2 > score_team1:
            match.winner = match.team2
        else:
            match.winner = None  # draw

        if match.winner:
            Leaderboard.update_after_match(self.tournament, match)

    # ---------- DataFrames for UI ---------- #
    def get_leaderboard_df(self) -> pd.DataFrame:
        standings = Leaderboard.get_standings(self.tournament)
        data = [
            {
                "Team": t.name,
                "Wins": t.wins,
                "Losses": t.losses,
                "Games Played": t.games_played,
                "Points": t.points,
            }
            for t in standings
        ]
        return pd.DataFrame(data)

    def get_matches_df(self) -> pd.DataFrame:
        rows = []
        for m in self.tournament.matches.values():
            rows.append(
                {
                    "Match ID": m.match_id,
                    "Team 1": m.team1,
                    "Team 2": m.team2,
                    "Date": m.match_date.strftime("%Y-%m-%d"),
                    "Time": m.match_time.strftime("%H:%M"),
                    "Venue": m.venue_name,
                    "Online/Offline": "Online" if m.is_online else "Offline",
                    "Score": f"{m.score_team1}-{m.score_team2}" if m.is_played else "",
                    "Winner": m.winner if m.winner else "",
                }
            )
        return pd.DataFrame(rows)

    # ---------- Persistence ---------- #
    def to_dict(self) -> dict:
        return {
            "name": self.tournament.name,
            "description": self.tournament.description,
            "teams": [
                {
                    "name": t.name,
                    "wins": t.wins,
                    "losses": t.losses,
                    "points": t.points,
                    "players": [asdict(p) for p in t.players],
                }
                for t in self.tournament.teams.values()
            ],
            "matches": [
                {
                    "match_id": m.match_id,
                    "team1": m.team1,
                    "team2": m.team2,
                    "match_date": m.match_date.isoformat(),
                    "match_time": m.match_time.strftime("%H:%M:%S"),
                    "venue_name": m.venue_name,
                    "is_online": m.is_online,
                    "score_team1": m.score_team1,
                    "score_team2": m.score_team2,
                    "winner": m.winner,
                }
                for m in self.tournament.matches.values()
            ],
            "fanvote": {
                "player_votes": self.fanvote.player_votes,
                "team_votes": self.fanvote.team_votes,
                "ign_votes": self.fanvote.ign_votes,
            },
            "achievements": {
                "badges": self.achievements.badges,
            },
        }

    @classmethod
    def from_dict(cls, data: dict, data_file: str = "esports_tournament_data.json") -> "TournamentManager":
        manager = cls(
            name=data.get("name", "My E-Sports Tournament"),
            description=data.get("description", ""),
            data_file=data_file,
        )

        # Load teams
        for t in data.get("teams", []):
            team = Team(
                name=t["name"],
                wins=t.get("wins", 0),
                losses=t.get("losses", 0),
                points=t.get("points", 0),
            )
            for p in t.get("players", []):
                player = Player(
                    name=p["name"],
                    ign=p["ign"],
                    role=p["role"],
                    team_name=p["team_name"],
                )
                team.add_player(player)
            manager.tournament.add_team(team)

        # Load matches
        for m in data.get("matches", []):
            match_date = date.fromisoformat(m["match_date"])
            h, mi, s = map(int, m["match_time"].split(":"))
            match_time = time(hour=h, minute=mi, second=s)
            match = Match(
                match_id=m["match_id"],
                team1=m["team1"],
                team2=m["team2"],
                match_date=match_date,
                match_time=match_time,
                venue_name=m["venue_name"],
                is_online=m["is_online"],
                score_team1=m.get("score_team1"),
                score_team2=m.get("score_team2"),
                winner=m.get("winner"),
            )
            manager.tournament.add_match(match)

        # Load fan votes
        fv = data.get("fanvote", {})
        manager.fanvote.player_votes = fv.get("player_votes", {})
        manager.fanvote.team_votes = fv.get("team_votes", {})
        manager.fanvote.ign_votes = fv.get("ign_votes", {})

        # Load achievements
        ach = data.get("achievements", {})
        manager.achievements.badges = ach.get("badges", {})

        return manager

    def save_to_file(self):
        data = self.to_dict()
        with open(self.data_file, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)

    @classmethod
    def load_from_file(cls, data_file: str = "esports_tournament_data.json") -> "TournamentManager":
        if os.path.exists(data_file):
            try:
                with open(data_file, "r", encoding="utf-8") as f:
                    data = json.load(f)
                return cls.from_dict(data, data_file=data_file)
            except Exception:
                return cls(data_file=data_file)
        else:
            return cls(data_file=data_file)
