from flask_sqlalchemy import SQLAlchemy
db = SQLAlchemy()

class Item(db.Model):
    __tablename__ = "users"
    id = db.Column(db.Integer, primary_key=True)
    fullname = db.Column("fullname", db.String(100), nullable=False)
    username = db.Column("username", db.String(20), nullable=False)
    def to_dict(self):
        return {"fullname": self.fullname, "username": self.username, "id": self.id}
