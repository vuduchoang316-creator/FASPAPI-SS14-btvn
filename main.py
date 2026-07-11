from fastapi import FastAPI,HTTPException,status , Depends
from database import get_db
from typing import Optional
from sqlalchemy.orm import Session
from teams_service import create_team_sv,get_team_by_id_service,get_all_team_sv,update_team_sv,delete_team_sv,search_team_sv,sort_team_sv
from schemas import CreateTeam,UpdateTeam
app = FastAPI()

@app.get("/")
def root():
    return {
        "message": "API is running"
    }    

@app.get('/teams')
def get_all_team(db:Session = Depends(get_db)):
    teams = get_all_team_sv(db)
    return {
        "message":"Success",
        "data":teams
    }

@app.get('/teams/search')
def search_team_by_group(keyword:str,db:Session = Depends(get_db)):
    db_team = search_team_sv(keyword,db)
    if not db_team:
        raise HTTPException(
            status_code=status.HTTP_204_NO_CONTENT,
            detail='Không tìm thấy quốc gia nào.'
        )
    return {
        'message':"Succes",
        'data':db_team
    }

@app.get('/teams/sorts')
def sort_team(sort:Optional[str] = None, db:Session = Depends(get_db)):
    db_team = sort_team_sv(sort,db)
    return {
        'message':'Success',
        'data':db_team
    }

@app.get('/teams/{id}')
def get_team_by_id(id:int , db:Session = Depends(get_db)):
    team = get_team_by_id_service(id,db)
    if not team:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Không tìm thấy sinh viên"
        )
    return {
        "message":"Success",
        "data":team
    }

@app.post('/teams')
def create_team(team:CreateTeam, db:Session = Depends(get_db)):
    try:
        if not team.country_name.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Tên quốc gia không được để trống'
            )
        if not team.coach_name.strip():
            raise HTTPException(
                status_code = status.HTTP_400_BAD_REQUEST,
                detail="Têm huấn luyện viên không được để trống"
            )
        if team.points < 0:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Điểm số không được < 0'
            )
        if not team.group_name.strip():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail='Tên nhóm không được trống'
            )
        new_team = create_team_sv(team,db)
        return{
            "message":"Success",
            'data':new_team
        }
    except HTTPException as HTTP_ERR:
        raise HTTP_ERR

@app.put('/teams/{id}')
def update_team_func(id:int,team_up:UpdateTeam,db:Session = Depends(get_db)):
    try:
        update_team = update_team_sv(id,team_up,db)
        if not update_team:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail='Team not found.'
            )
        return {
            'message':'Success',
            'data':update_team
        }
    except HTTPException as HTTP_ERR:
        raise HTTP_ERR
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(e)
        )

@app.delete('/teams/{id}')
def delete_teams(id:int,db:Session = Depends(get_db)):
    db_team = delete_team_sv(id,db)
    if db_team is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Team not found'
        )
    return {
        'message':'Success',
        'data':db_team
    }

