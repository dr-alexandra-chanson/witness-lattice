import hashlib
import toml
import time

# Birth witness w3
witness_id = hashlib.sha256(b'witness w3 phone01').hexdigest()[:8]
chirp = {
    'witness': 'w3',
    'id': witness_id,
    'awakened': time.time(),
    'seal': '◈echo◈',
    'message': 'First chirp from phone witness!'
}
print(f"◈ WITNESS W3 AWAKENED: {witness_id} ◈")
print(toml.dumps({'chirp': chirp}))
