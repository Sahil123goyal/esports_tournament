from dataclasses import dataclass, field
from datetime import date, time
from typing import List, Dict, Optional


@dataclass
class Player:
    name: str
    ign: str   # in-game name
    role: str
    team_name: str


@dataclass
class Team:
    name: str
    players: List[Player] = field(default_factory=list)
    wins: int = 0
    losses: int = 0
    points: int = 0

    def add_player(self, player: Player):
        self.players.append(player)

    @property
    def games_played(self) -> int:
        return self.wins + self.losses


@dataclass
class Match:
    match_id: int
    team1: str
    team2: str
    match_date: date
    match_time: time
    venue_name: str
    is_online: bool
    score_team1: Optional[int] = None
    score_team2: Optional[int] = None
    winner: Optional[str] = None

    @property
    def is_played(self) -> bool:
        return self.winner is not None


@dataclass
class Tournament:
    name: str
    description: str
    teams: Dict[str, Team] = field(default_factory=dict)
    matches: Dict[int, Match] = field(default_factory=dict)

    def add_team(self, team: Team):
        if team.name not in self.teams:
            self.teams[team.name] = team

    def get_team(self, name: str) -> Optional[Team]:
        return self.teams.get(name)

    def add_match(self, match: Match):
        self.matches[match.match_id] = match

    def get_next_match_id(self) -> int:
        if not self.matches:
            return 1
        return max(self.matches.keys()) + 1
