from .. import db, app

def _mask(value):
    """Zwraca maske o tej samej dlugosci co wartosc (zachowujemy dlugosc, ale nie zawartosc)"""
    if value is None:
        return None
    return '*' * len(str(value))


# Customer model
class Customer(db.Model):
    __tablename__ = 'customers'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(64), unique=True, index=True)
    city = db.Column(db.String(64))
    age = db.Column(db.Integer)
    pesel = db.Column(db.String(64))
    street = db.Column(db.String(128))
    appNo = db.Column(db.String(10))

    def __init__(self, name, city, age, pesel, street, appNo):
        self.name = name
        self.city = city
        self.age = age
        self.pesel = pesel
        self.street = street
        self.appNo = appNo
        # Wypisujemy tylko zamaskowana reprezetnacje
        print("Getting: " + str(self.safe_repr()),flush=True)

    def __repr__(self):
        return f"Customer(ID: {self.id}, Name: {self.name}, City: {self.city}, Age: {self.age}, Pesel: {self.pesel}, Street: {self.street}, AppNo: {self.appNo})"

    def safe_repr(self):
        """Reprezentacja bez ujawniania wrazliwych pol (pesel, street, appNo)."""
        masked_pesel = _mask(self.pesel)
        masked_street = _mask(self.street)
        masked_appno = _mask(self.appNo)
        return (f"Customer(ID: {self.id}, Name: {self.name}, City: {self.city}, Age: {self.age}, "
                f"Pesel: {masked_pesel}, Street: {masked_street}, AppNo: {masked_appno})")


with app.app_context():
    db.create_all()
