sign_up_schema = {
  'type': 'object',
  'properties': {
    'name': {'type': 'string'},
    'lastName': {'type': 'string'},
    'email': {'type': 'string', 'format': 'email'},
    'password': {'type': 'string'},
  },
  'required': ['name', 'lastName', 'email', 'password']
}
