from basketball_stats_config.config.config_provider import IConfigProvider
from basketball_stats_db.config.connection import Connection

class ConnectionProvider():
    def __init__(self, config_provider: IConfigProvider):
        self._set_config_provider(config_provider)

    def get_connection(self, config_path: str) -> Connection:
        connection_dict = self._get_config_provider().get(config_path)
        return Connection(*connection_dict)