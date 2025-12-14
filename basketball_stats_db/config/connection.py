class Connection():
    def _init__(
        self,
        user: str,
        password: str,
        host: str,
        port: str,
        schema: str
    ):  
        self._set_user(user)
        self._set_password(password)
        self._set_host(host)
        self._set_port(port)
        self._set_schema(schema)
        self._set_connection_url()
    
    def get_connection_url(self) -> str:
        if not self.connection_url:
            self._set_connection_url()

        return self.connection_url
    
    def _set_connection_url(self):
        connection_url = f"{self._get_user()}"

        if self._get_password():
            connection_url += f":{self._get_password()}"

        connection_url += f"@{self._get_host()}:{self._get_port()}"
        
        if self._get_schema():
            connection_url += f"/{self._get_schema()}"

        self.connection_url = connection_url

    def _set_user(self, user):
        self.user = user

    def _get_user(self) -> str:
        return self.user

    def _set_password(self, password):
        self.password = password

    def _get_password(self) -> str:
        return self.password

    def _set_host(self, host):
        self.host = host

    def _get_host(self) -> str:
        return self.host

    def _set_port(self, port):
        self.port = port

    def _get_port(self) -> str:
        return self.port

    def _set_schema(self, schema): 
        self.schema = schema

    def _get_schema(self) -> str:
        return self.schema
