from main import db
from main import app 

with app.app_context():
    db.create_all()
    print('Aqui ta tudo ok pae')