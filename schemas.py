from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    full_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    full_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Workspaces(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadWorkspaces(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class WorkspaceMembers(BaseModel):
    workspace_id: int
    user_id: int
    role: Optional[str]=None
    joined_at: Optional[Any]=None


class ReadWorkspaceMembers(BaseModel):
    workspace_id: int
    user_id: int
    role: Optional[str]=None
    joined_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Projects(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadProjects(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Lists(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadLists(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_archived: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tasks(BaseModel):
    list_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    start_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadTasks(BaseModel):
    list_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[Any]=None
    start_date: Optional[Any]=None
    is_completed: Optional[int]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None


class ReadComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[Any]=None
    updated_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Tags(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None


class ReadTags(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class TaskTags(BaseModel):
    task_id: int
    tag_id: int


class ReadTaskTags(BaseModel):
    task_id: int
    tag_id: int
    class Config:
        from_attributes = True




class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    full_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Optional[int]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    username: Optional[str]=None
    full_name: Optional[str]=None
    avatar_url: Optional[str]=None
    status: Optional[str]=None
    is_verified: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWorkspaces(BaseModel):
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTasks(BaseModel):
    list_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[str]=None
    start_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: Optional[int]=None
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTagsId(BaseModel):
    id: Optional[int]=None
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostProjects(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostWorkspaceMembers(BaseModel):
    workspace_id: Optional[int]=None
    user_id: Optional[int]=None
    role: Optional[str]=None
    joined_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutWorkspaceMembersWorkspaceId(BaseModel):
    workspace_id: Optional[int]=None
    user_id: Optional[int]=None
    role: Optional[str]=None
    joined_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTasksId(BaseModel):
    id: Optional[int]=None
    list_id: Optional[int]=None
    assignee_id: Optional[int]=None
    creator_id: Optional[int]=None
    title: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    priority: Optional[str]=None
    due_date: Optional[str]=None
    start_date: Optional[str]=None
    is_completed: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTags(BaseModel):
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    color: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutProjectsId(BaseModel):
    id: Optional[int]=None
    workspace_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    status: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostTaskTags(BaseModel):
    task_id: Optional[int]=None
    tag_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutWorkspacesId(BaseModel):
    id: Optional[int]=None
    owner_id: Optional[int]=None
    name: Optional[str]=None
    description: Optional[str]=None
    slug: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLists(BaseModel):
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    task_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutTaskTagsTaskId(BaseModel):
    task_id: Optional[int]=None
    tag_id: Optional[int]=None

    class Config:
        from_attributes = True



class PutListsId(BaseModel):
    id: Optional[int]=None
    project_id: Optional[int]=None
    name: Optional[str]=None
    order_index: Optional[int]=None
    is_archived: Optional[int]=None
    created_at: Optional[str]=None
    updated_at: Optional[str]=None

    class Config:
        from_attributes = True

