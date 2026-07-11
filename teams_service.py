from sqlalchemy.orm import Session
from models import TeamModel
from schemas import CreateTeam,UpdateTeam
from sqlalchemy import func

def get_all_team_sv(db:Session):
    list_team = db.query(TeamModel).all()
    return list_team

def create_team_sv(create_team:CreateTeam,db:Session):
    new_team = TeamModel(**create_team.model_dump())
    db.add(new_team)
    db.commit()
    db.refresh(new_team)
    return new_team

def get_team_by_id_service(id:int , db:Session):
    team = db.query(TeamModel).filter(TeamModel.id == id).first()
    return team

def update_team_sv(id:int,update_team:UpdateTeam,db:Session):
    db_team = db.query(TeamModel).filter(TeamModel.id == id).first()
    if db_team is None:
        return None
    up_team = update_team.model_dump(exclude_unset=True)
    for key , value in up_team.items():
        setattr(db_team,key,value)
    db.commit()
    db.refresh(db_team)
    return db_team
    
def delete_team_sv(id:int,db:Session):
    db_team = db.query(TeamModel).filter(TeamModel.id == id).first()
    delete_team = db_team
    if not db_team:
        return db_team
    db.delete(db_team)
    db.commit()
    return delete_team

def search_team_sv(keyword:str ,db:Session):
    db_team = db.query(TeamModel).filter(func.lower(TeamModel.group_name).like(f"%{keyword.lower()}")).all()
    return db_team


def sort_team_sv(sort:str|None,db:Session):
    db_team = db.query(TeamModel)
    if sort == 'asc':
        db_team = db_team.order_by(TeamModel.points.asc())
    elif sort == 'desc':
        db_team = db_team.order_by(TeamModel.points.desc())
    return db_team.all()