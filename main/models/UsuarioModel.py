class UsuarioModel:
    def __init__(self, id = None, name = None, last_name = None, email = None, user_name = None, password = None):

        self.id        = id
        self.name      = name
        self.last_name = last_name
        self.email     = email
        self.user_name = user_name
        self.password  = password

    def __repr__(self) -> str:
        return f"[id:       { self.id }, \n" \
               f"name:      { self.name }, \n" \
               f"last_name: { self.last_name }, \n" \
               f"email:     { self.email }, \n" \
               f"user_name: { self.user_name }, \n" \
               f"password:  { self.password }] \n \n"