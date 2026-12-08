from dataclasses import dataclass

from app.PluginInterface import Params


@dataclass
class AggroConfigServer:
    host: str
    port: int


@dataclass
class AggroConfig:
    server: AggroConfigServer
    db_path: str
    plugins: dict[str, Params]
    graph: dict[str, list[str]]
