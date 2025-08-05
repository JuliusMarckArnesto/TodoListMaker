import datetime
from peewee import *

from flask_bcrypt import generate_password_hash
from flask_login import UserMixin

db = SqliteDatabase('list.db')

class User(UserMixin, Model):
	username = CharField(unique=True)
	email = CharField(unique=True)
	password = CharField(max_length=100)

	class Meta:
		database = db

	@classmethod	
	def create_user(cls, username, email, password):
		try:
			with db.transaction():
				cls.create(
					username=username,
					email=email,
					password=generate_password_hash(password)
				)
		except IntegrityError:
			raise ValueError("User already exists")

class Todo(Model):
	title = CharField()
	content = CharField()
	priority = CharField()
	date = DateField()
	userid = IntegerField()
	is_done = BooleanField(default=False)

	class Meta:
		database = db

	@classmethod
	def create_task(cls, title, content, priority, date, userid, is_done):
		with db.transaction():
			cls.create(
				title=title,
				content=content,
				priority=priority,
				date=date,
				userid = userid,
				is_done = is_done
			)
# Assuming you're using the same database instance
class Note(Model):
    user = ForeignKeyField(User, related_name='notes')
    title = CharField()
    content = TextField()
    created_at = DateTimeField(default=datetime.datetime.now)

    class Meta:
        database = db

def initialize():
	db.connect()
	db.create_tables([User, Todo, Note], safe=True)
	db.close()


