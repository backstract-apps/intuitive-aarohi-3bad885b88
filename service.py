from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    full_name: str = raw_data.full_name
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "email": email,
        "status": status,
        "username": username,
        "full_name": full_name,
        "avatar_url": avatar_url,
        "created_at": created_at,
        "updated_at": updated_at,
        "is_verified": is_verified,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    username: str = raw_data.username
    full_name: str = raw_data.full_name
    avatar_url: str = raw_data.avatar_url
    status: str = raw_data.status
    is_verified: int = raw_data.is_verified
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "status": status,
            "username": username,
            "full_name": full_name,
            "avatar_url": avatar_url,
            "created_at": created_at,
            "updated_at": updated_at,
            "is_verified": is_verified,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def get_workspace_members(db: Session):

    query = db.query(models.WorkspaceMembers)

    workspace_members_all = query.all()
    workspace_members_all = (
        [new_data.to_dict() for new_data in workspace_members_all]
        if workspace_members_all
        else workspace_members_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_all": workspace_members_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_workspaces_id(db: Session, id: int):

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))

    workspaces_one = query.first()

    workspaces_one = (
        (
            workspaces_one.to_dict()
            if hasattr(workspaces_one, "to_dict")
            else vars(workspaces_one)
        )
        if workspaces_one
        else workspaces_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_one": workspaces_one},
    }
    return res


async def post_workspaces(db: Session, raw_data: schemas.PostWorkspaces):
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    description: str = raw_data.description
    slug: str = raw_data.slug
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "slug": slug,
        "owner_id": owner_id,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
    }
    new_workspaces = models.Workspaces(**record_to_be_added)
    db.add(new_workspaces)
    db.commit()
    db.refresh(new_workspaces)
    workspaces_inserted_record = new_workspaces.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_inserted_record": workspaces_inserted_record},
    }
    return res


async def get_workspaces(db: Session):

    query = db.query(models.Workspaces)

    workspaces_all = query.all()
    workspaces_all = (
        [new_data.to_dict() for new_data in workspaces_all]
        if workspaces_all
        else workspaces_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_all": workspaces_all},
    }
    return res


async def get_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    projects_one = query.first()

    projects_one = (
        (
            projects_one.to_dict()
            if hasattr(projects_one, "to_dict")
            else vars(projects_one)
        )
        if projects_one
        else projects_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_one": projects_one},
    }
    return res


async def delete_projects_id(db: Session, id: int):

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        projects_deleted = record_to_delete.to_dict()
    else:
        projects_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_deleted": projects_deleted},
    }
    return res


async def post_tasks(db: Session, raw_data: schemas.PostTasks):
    list_id: int = raw_data.list_id
    assignee_id: int = raw_data.assignee_id
    creator_id: int = raw_data.creator_id
    title: str = raw_data.title
    description: str = raw_data.description
    status: str = raw_data.status
    priority: str = raw_data.priority
    due_date: str = raw_data.due_date
    start_date: str = raw_data.start_date
    is_completed: int = raw_data.is_completed
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "title": title,
        "status": status,
        "list_id": list_id,
        "due_date": due_date,
        "priority": priority,
        "created_at": created_at,
        "creator_id": creator_id,
        "start_date": start_date,
        "updated_at": updated_at,
        "assignee_id": assignee_id,
        "description": description,
        "is_completed": is_completed,
    }
    new_tasks = models.Tasks(**record_to_be_added)
    db.add(new_tasks)
    db.commit()
    db.refresh(new_tasks)
    tasks_inserted_record = new_tasks.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_inserted_record": tasks_inserted_record},
    }
    return res


async def delete_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tasks_deleted = record_to_delete.to_dict()
    else:
        tasks_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_deleted": tasks_deleted},
    }
    return res


async def get_task_tags(db: Session):

    query = db.query(models.TaskTags)

    task_tags_all = query.all()
    task_tags_all = (
        [new_data.to_dict() for new_data in task_tags_all]
        if task_tags_all
        else task_tags_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_all": task_tags_all},
    }
    return res


async def get_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    task_tags_one = query.first()

    task_tags_one = (
        (
            task_tags_one.to_dict()
            if hasattr(task_tags_one, "to_dict")
            else vars(task_tags_one)
        )
        if task_tags_one
        else task_tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_one": task_tags_one},
    }
    return res


async def get_projects(db: Session):

    query = db.query(models.Projects)

    projects_all = query.all()
    projects_all = (
        [new_data.to_dict() for new_data in projects_all]
        if projects_all
        else projects_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_all": projects_all},
    }
    return res


async def delete_lists_id(db: Session, id: int):

    query = db.query(models.Lists)
    query = query.filter(and_(models.Lists.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        lists_deleted = record_to_delete.to_dict()
    else:
        lists_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_deleted": lists_deleted},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "task_id": task_id,
            "user_id": user_id,
            "created_at": created_at,
            "updated_at": updated_at,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res


async def put_tags_id(db: Session, raw_data: schemas.PutTagsId):
    id: int = raw_data.id
    workspace_id: int = raw_data.workspace_id
    name: str = raw_data.name
    color: str = raw_data.color
    created_at: str = raw_data.created_at

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))
    tags_edited_record = query.first()

    if tags_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "color": color,
            "created_at": created_at,
            "workspace_id": workspace_id,
        }.items():
            setattr(tags_edited_record, key, value)

        db.commit()
        db.refresh(tags_edited_record)

        tags_edited_record = (
            tags_edited_record.to_dict()
            if hasattr(tags_edited_record, "to_dict")
            else vars(tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_edited_record": tags_edited_record},
    }
    return res


async def get_workspace_members_workspace_id(db: Session, workspace_id: int):

    query = db.query(models.WorkspaceMembers)
    query = query.filter(and_(models.WorkspaceMembers.workspace_id == workspace_id))

    workspace_members_one = query.first()

    workspace_members_one = (
        (
            workspace_members_one.to_dict()
            if hasattr(workspace_members_one, "to_dict")
            else vars(workspace_members_one)
        )
        if workspace_members_one
        else workspace_members_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_one": workspace_members_one},
    }
    return res


async def post_projects(db: Session, raw_data: schemas.PostProjects):
    workspace_id: int = raw_data.workspace_id
    name: str = raw_data.name
    description: str = raw_data.description
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "status": status,
        "created_at": created_at,
        "updated_at": updated_at,
        "description": description,
        "workspace_id": workspace_id,
    }
    new_projects = models.Projects(**record_to_be_added)
    db.add(new_projects)
    db.commit()
    db.refresh(new_projects)
    projects_inserted_record = new_projects.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_inserted_record": projects_inserted_record},
    }
    return res


async def get_tasks(db: Session):

    query = db.query(models.Tasks)

    tasks_all = query.all()
    tasks_all = (
        [new_data.to_dict() for new_data in tasks_all] if tasks_all else tasks_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_all": tasks_all},
    }
    return res


async def get_lists(db: Session):

    query = db.query(models.Lists)

    lists_all = query.all()
    lists_all = (
        [new_data.to_dict() for new_data in lists_all] if lists_all else lists_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_all": lists_all},
    }
    return res


async def get_lists_id(db: Session, id: int):

    query = db.query(models.Lists)
    query = query.filter(and_(models.Lists.id == id))

    lists_one = query.first()

    lists_one = (
        (lists_one.to_dict() if hasattr(lists_one, "to_dict") else vars(lists_one))
        if lists_one
        else lists_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_one": lists_one},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def get_tags(db: Session):

    query = db.query(models.Tags)

    tags_all = query.all()
    tags_all = [new_data.to_dict() for new_data in tags_all] if tags_all else tags_all

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_all": tags_all},
    }
    return res


async def post_workspace_members(db: Session, raw_data: schemas.PostWorkspaceMembers):
    workspace_id: int = raw_data.workspace_id
    user_id: int = raw_data.user_id
    role: str = raw_data.role
    joined_at: str = raw_data.joined_at

    record_to_be_added = {
        "role": role,
        "user_id": user_id,
        "joined_at": joined_at,
        "workspace_id": workspace_id,
    }
    new_workspace_members = models.WorkspaceMembers(**record_to_be_added)
    db.add(new_workspace_members)
    db.commit()
    db.refresh(new_workspace_members)
    workspace_members_inserted_record = new_workspace_members.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "workspace_members_inserted_record": workspace_members_inserted_record
        },
    }
    return res


async def get_tasks_id(db: Session, id: int):

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))

    tasks_one = query.first()

    tasks_one = (
        (tasks_one.to_dict() if hasattr(tasks_one, "to_dict") else vars(tasks_one))
        if tasks_one
        else tasks_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_one": tasks_one},
    }
    return res


async def put_workspace_members_workspace_id(
    db: Session, raw_data: schemas.PutWorkspaceMembersWorkspaceId
):
    workspace_id: int = raw_data.workspace_id
    user_id: int = raw_data.user_id
    role: str = raw_data.role
    joined_at: str = raw_data.joined_at

    query = db.query(models.WorkspaceMembers)
    query = query.filter(and_(models.WorkspaceMembers.workspace_id == workspace_id))
    workspace_members_edited_record = query.first()

    if workspace_members_edited_record:
        for key, value in {
            "role": role,
            "user_id": user_id,
            "joined_at": joined_at,
            "workspace_id": workspace_id,
        }.items():
            setattr(workspace_members_edited_record, key, value)

        db.commit()
        db.refresh(workspace_members_edited_record)

        workspace_members_edited_record = (
            workspace_members_edited_record.to_dict()
            if hasattr(workspace_members_edited_record, "to_dict")
            else vars(workspace_members_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_edited_record": workspace_members_edited_record},
    }
    return res


async def put_tasks_id(db: Session, raw_data: schemas.PutTasksId):
    id: int = raw_data.id
    list_id: int = raw_data.list_id
    assignee_id: int = raw_data.assignee_id
    creator_id: int = raw_data.creator_id
    title: str = raw_data.title
    description: str = raw_data.description
    status: str = raw_data.status
    priority: str = raw_data.priority
    due_date: str = raw_data.due_date
    start_date: str = raw_data.start_date
    is_completed: int = raw_data.is_completed
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Tasks)
    query = query.filter(and_(models.Tasks.id == id))
    tasks_edited_record = query.first()

    if tasks_edited_record:
        for key, value in {
            "id": id,
            "title": title,
            "status": status,
            "list_id": list_id,
            "due_date": due_date,
            "priority": priority,
            "created_at": created_at,
            "creator_id": creator_id,
            "start_date": start_date,
            "updated_at": updated_at,
            "assignee_id": assignee_id,
            "description": description,
            "is_completed": is_completed,
        }.items():
            setattr(tasks_edited_record, key, value)

        db.commit()
        db.refresh(tasks_edited_record)

        tasks_edited_record = (
            tasks_edited_record.to_dict()
            if hasattr(tasks_edited_record, "to_dict")
            else vars(tasks_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tasks_edited_record": tasks_edited_record},
    }
    return res


async def get_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    tags_one = query.first()

    tags_one = (
        (tags_one.to_dict() if hasattr(tags_one, "to_dict") else vars(tags_one))
        if tags_one
        else tags_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_one": tags_one},
    }
    return res


async def post_tags(db: Session, raw_data: schemas.PostTags):
    workspace_id: int = raw_data.workspace_id
    name: str = raw_data.name
    color: str = raw_data.color
    created_at: str = raw_data.created_at

    record_to_be_added = {
        "name": name,
        "color": color,
        "created_at": created_at,
        "workspace_id": workspace_id,
    }
    new_tags = models.Tags(**record_to_be_added)
    db.add(new_tags)
    db.commit()
    db.refresh(new_tags)
    tags_inserted_record = new_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_inserted_record": tags_inserted_record},
    }
    return res


async def put_projects_id(db: Session, raw_data: schemas.PutProjectsId):
    id: int = raw_data.id
    workspace_id: int = raw_data.workspace_id
    name: str = raw_data.name
    description: str = raw_data.description
    status: str = raw_data.status
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Projects)
    query = query.filter(and_(models.Projects.id == id))
    projects_edited_record = query.first()

    if projects_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "status": status,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
            "workspace_id": workspace_id,
        }.items():
            setattr(projects_edited_record, key, value)

        db.commit()
        db.refresh(projects_edited_record)

        projects_edited_record = (
            projects_edited_record.to_dict()
            if hasattr(projects_edited_record, "to_dict")
            else vars(projects_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"projects_edited_record": projects_edited_record},
    }
    return res


async def post_task_tags(db: Session, raw_data: schemas.PostTaskTags):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id

    record_to_be_added = {"tag_id": tag_id, "task_id": task_id}
    new_task_tags = models.TaskTags(**record_to_be_added)
    db.add(new_task_tags)
    db.commit()
    db.refresh(new_task_tags)
    task_tags_inserted_record = new_task_tags.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_inserted_record": task_tags_inserted_record},
    }
    return res


async def put_workspaces_id(db: Session, raw_data: schemas.PutWorkspacesId):
    id: int = raw_data.id
    owner_id: int = raw_data.owner_id
    name: str = raw_data.name
    description: str = raw_data.description
    slug: str = raw_data.slug
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))
    workspaces_edited_record = query.first()

    if workspaces_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "slug": slug,
            "owner_id": owner_id,
            "created_at": created_at,
            "updated_at": updated_at,
            "description": description,
        }.items():
            setattr(workspaces_edited_record, key, value)

        db.commit()
        db.refresh(workspaces_edited_record)

        workspaces_edited_record = (
            workspaces_edited_record.to_dict()
            if hasattr(workspaces_edited_record, "to_dict")
            else vars(workspaces_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_edited_record": workspaces_edited_record},
    }
    return res


async def post_lists(db: Session, raw_data: schemas.PostLists):
    project_id: int = raw_data.project_id
    name: str = raw_data.name
    order_index: int = raw_data.order_index
    is_archived: int = raw_data.is_archived
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "name": name,
        "created_at": created_at,
        "project_id": project_id,
        "updated_at": updated_at,
        "is_archived": is_archived,
        "order_index": order_index,
    }
    new_lists = models.Lists(**record_to_be_added)
    db.add(new_lists)
    db.commit()
    db.refresh(new_lists)
    lists_inserted_record = new_lists.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_inserted_record": lists_inserted_record},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    task_id: int = raw_data.task_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    record_to_be_added = {
        "content": content,
        "task_id": task_id,
        "user_id": user_id,
        "created_at": created_at,
        "updated_at": updated_at,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def delete_workspace_members_workspace_id(db: Session, workspace_id: int):

    query = db.query(models.WorkspaceMembers)
    query = query.filter(and_(models.WorkspaceMembers.workspace_id == workspace_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workspace_members_deleted = record_to_delete.to_dict()
    else:
        workspace_members_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspace_members_deleted": workspace_members_deleted},
    }
    return res


async def put_task_tags_task_id(db: Session, raw_data: schemas.PutTaskTagsTaskId):
    task_id: int = raw_data.task_id
    tag_id: int = raw_data.tag_id

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))
    task_tags_edited_record = query.first()

    if task_tags_edited_record:
        for key, value in {"tag_id": tag_id, "task_id": task_id}.items():
            setattr(task_tags_edited_record, key, value)

        db.commit()
        db.refresh(task_tags_edited_record)

        task_tags_edited_record = (
            task_tags_edited_record.to_dict()
            if hasattr(task_tags_edited_record, "to_dict")
            else vars(task_tags_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_edited_record": task_tags_edited_record},
    }
    return res


async def put_lists_id(db: Session, raw_data: schemas.PutListsId):
    id: int = raw_data.id
    project_id: int = raw_data.project_id
    name: str = raw_data.name
    order_index: int = raw_data.order_index
    is_archived: int = raw_data.is_archived
    created_at: str = raw_data.created_at
    updated_at: str = raw_data.updated_at

    query = db.query(models.Lists)
    query = query.filter(and_(models.Lists.id == id))
    lists_edited_record = query.first()

    if lists_edited_record:
        for key, value in {
            "id": id,
            "name": name,
            "created_at": created_at,
            "project_id": project_id,
            "updated_at": updated_at,
            "is_archived": is_archived,
            "order_index": order_index,
        }.items():
            setattr(lists_edited_record, key, value)

        db.commit()
        db.refresh(lists_edited_record)

        lists_edited_record = (
            lists_edited_record.to_dict()
            if hasattr(lists_edited_record, "to_dict")
            else vars(lists_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"lists_edited_record": lists_edited_record},
    }
    return res


async def delete_workspaces_id(db: Session, id: int):

    query = db.query(models.Workspaces)
    query = query.filter(and_(models.Workspaces.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        workspaces_deleted = record_to_delete.to_dict()
    else:
        workspaces_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"workspaces_deleted": workspaces_deleted},
    }
    return res


async def delete_task_tags_task_id(db: Session, task_id: int):

    query = db.query(models.TaskTags)
    query = query.filter(and_(models.TaskTags.task_id == task_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        task_tags_deleted = record_to_delete.to_dict()
    else:
        task_tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"task_tags_deleted": task_tags_deleted},
    }
    return res


async def delete_tags_id(db: Session, id: int):

    query = db.query(models.Tags)
    query = query.filter(and_(models.Tags.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        tags_deleted = record_to_delete.to_dict()
    else:
        tags_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"tags_deleted": tags_deleted},
    }
    return res
