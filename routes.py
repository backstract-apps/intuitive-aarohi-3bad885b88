from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine
models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/users/id/')
async def get_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/users/')
async def post_users(raw_data: schemas.PostUsers, db: Session = Depends(get_db)):
    try:
        return await service.post_users(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/users/id/')
async def put_users_id(raw_data: schemas.PutUsersId, db: Session = Depends(get_db)):
    try:
        return await service.put_users_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/workspace_members/')
async def get_workspace_members(db: Session = Depends(get_db)):
    try:
        return await service.get_workspace_members(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/users/')
async def get_users(db: Session = Depends(get_db)):
    try:
        return await service.get_users(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/users/id/')
async def delete_users_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_users_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/workspaces/id/')
async def get_workspaces_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_workspaces_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/workspaces/')
async def post_workspaces(raw_data: schemas.PostWorkspaces, db: Session = Depends(get_db)):
    try:
        return await service.post_workspaces(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/workspaces/')
async def get_workspaces(db: Session = Depends(get_db)):
    try:
        return await service.get_workspaces(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/projects/id/')
async def get_projects_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_projects_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/projects/id/')
async def delete_projects_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_projects_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tasks/')
async def post_tasks(raw_data: schemas.PostTasks, db: Session = Depends(get_db)):
    try:
        return await service.post_tasks(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tasks/id/')
async def delete_tasks_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_tasks_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/task_tags/')
async def get_task_tags(db: Session = Depends(get_db)):
    try:
        return await service.get_task_tags(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/task_tags/task_id/')
async def get_task_tags_task_id(task_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_task_tags_task_id(db, task_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/projects/')
async def get_projects(db: Session = Depends(get_db)):
    try:
        return await service.get_projects(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/lists/id/')
async def delete_lists_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_lists_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/comments/id/')
async def get_comments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_comments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/comments/id/')
async def put_comments_id(raw_data: schemas.PutCommentsId, db: Session = Depends(get_db)):
    try:
        return await service.put_comments_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/comments/id/')
async def delete_comments_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_comments_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tags/id/')
async def put_tags_id(raw_data: schemas.PutTagsId, db: Session = Depends(get_db)):
    try:
        return await service.put_tags_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/workspace_members/workspace_id/')
async def get_workspace_members_workspace_id(workspace_id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_workspace_members_workspace_id(db, workspace_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/projects/')
async def post_projects(raw_data: schemas.PostProjects, db: Session = Depends(get_db)):
    try:
        return await service.post_projects(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tasks/')
async def get_tasks(db: Session = Depends(get_db)):
    try:
        return await service.get_tasks(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/lists/')
async def get_lists(db: Session = Depends(get_db)):
    try:
        return await service.get_lists(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/lists/id/')
async def get_lists_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_lists_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/comments/')
async def get_comments(db: Session = Depends(get_db)):
    try:
        return await service.get_comments(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tags/')
async def get_tags(db: Session = Depends(get_db)):
    try:
        return await service.get_tags(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/workspace_members/')
async def post_workspace_members(raw_data: schemas.PostWorkspaceMembers, db: Session = Depends(get_db)):
    try:
        return await service.post_workspace_members(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tasks/id/')
async def get_tasks_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_tasks_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/workspace_members/workspace_id/')
async def put_workspace_members_workspace_id(raw_data: schemas.PutWorkspaceMembersWorkspaceId, db: Session = Depends(get_db)):
    try:
        return await service.put_workspace_members_workspace_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/tasks/id/')
async def put_tasks_id(raw_data: schemas.PutTasksId, db: Session = Depends(get_db)):
    try:
        return await service.put_tasks_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/tags/id/')
async def get_tags_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_tags_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/tags/')
async def post_tags(raw_data: schemas.PostTags, db: Session = Depends(get_db)):
    try:
        return await service.post_tags(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/projects/id/')
async def put_projects_id(raw_data: schemas.PutProjectsId, db: Session = Depends(get_db)):
    try:
        return await service.put_projects_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/task_tags/')
async def post_task_tags(raw_data: schemas.PostTaskTags, db: Session = Depends(get_db)):
    try:
        return await service.post_task_tags(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/workspaces/id/')
async def put_workspaces_id(raw_data: schemas.PutWorkspacesId, db: Session = Depends(get_db)):
    try:
        return await service.put_workspaces_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/lists/')
async def post_lists(raw_data: schemas.PostLists, db: Session = Depends(get_db)):
    try:
        return await service.post_lists(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/comments/')
async def post_comments(raw_data: schemas.PostComments, db: Session = Depends(get_db)):
    try:
        return await service.post_comments(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/workspace_members/workspace_id/')
async def delete_workspace_members_workspace_id(workspace_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_workspace_members_workspace_id(db, workspace_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/task_tags/task_id/')
async def put_task_tags_task_id(raw_data: schemas.PutTaskTagsTaskId, db: Session = Depends(get_db)):
    try:
        return await service.put_task_tags_task_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/lists/id/')
async def put_lists_id(raw_data: schemas.PutListsId, db: Session = Depends(get_db)):
    try:
        return await service.put_lists_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/workspaces/id/')
async def delete_workspaces_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_workspaces_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/task_tags/task_id/')
async def delete_task_tags_task_id(task_id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_task_tags_task_id(db, task_id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/tags/id/')
async def delete_tags_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_tags_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

