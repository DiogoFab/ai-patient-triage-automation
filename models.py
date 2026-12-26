from datetime import datetime
from peewee import *

db = SqliteDatabase("triage.db")

class PatientMessage(Model):
    filename = CharField()
    patient = CharField()
    intent = CharField()
    priority = IntegerField()
    summary = TextField()
    created_at = DateTimeField(default=datetime.now)
    
    class Meta:
        database = db
        table_name = "patient_message"
        
# Connect and create the table
db.connect()
db.create_tables([PatientMessage])