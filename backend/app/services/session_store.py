class SessionStore:
    def __init__(self):
        self.cookies = {}
        self.headers = {}
        self.storage = {}

    def save(self, domain, cookies=None, headers=None, storage=None):
        if cookies:
            self.cookies[domain] = cookies
        if headers:
            self.headers[domain] = headers
        if storage:
            self.storage[domain] = storage

    def get(self, domain):
        return {
            "cookies": self.cookies.get(domain, []),
            "headers": self.headers.get(domain, {}),
            "storage": self.storage.get(domain, {})
        }


session_store = SessionStore()