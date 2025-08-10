from tortoise import fields
from tortoise.models import Model

class User(Model):
    id = fields.IntField(pk=True)
    username = fields.CharField(50, unique=True)
    email = fields.CharField(255, unique=True)
    password_hash = fields.CharField(255)
    role = fields.CharField(20, default="viewer")  # owner, contributor, viewer
    created_at = fields.DatetimeField(auto_now_add=True)

class Project(Model):
    id = fields.IntField(pk=True)
    name = fields.CharField(100)
    description = fields.TextField(null=True)
    owner = fields.ForeignKeyField("models.User", related_name="projects")
    created_at = fields.DatetimeField(auto_now_add=True)

class Task(Model):
    id = fields.IntField(pk=True)
    title = fields.CharField(100)
    description = fields.TextField(null=True)
    status = fields.CharField(20, default="todo")  # todo, in-progress, done
    project = fields.ForeignKeyField("models.Project", related_name="tasks")
    assigned_to = fields.ForeignKeyField("models.User", related_name="tasks", null=True)
    created_at = fields.DatetimeField(auto_now_add=True)
