from fastapi import status, HTTPException, Depends, APIRouter
from sqlalchemy.exc import IntegrityError
from app import models , schemas, utiles
from app.database import get_db
from sqlalchemy.orm import Session

router = APIRouter(
    prefix='/users',
    tags=['Users']
)

@router.post('/', status_code=status.HTTP_201_CREATED, response_model=schemas.UserOut)
def create_user(user : schemas.UserCreate, db : Session = Depends(get_db)) :

    #hash the password --> user.password
    hashed_password = utiles.hash(user.password)

    new_user = models.User(
        email = user.email,
        password = hashed_password
    )
    try : 
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
    except IntegrityError :
        db.rollback()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="a user with this email already exist"
        )
    
    return new_user

@router.get('/{id}', response_model= schemas.UserOut)
def get_user(id : int, db : Session = Depends(get_db)) :

    user = db.query(models.User).filter(models.User.id == id).first()
    
    if user is None :
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"user with id : {id} does not exist")
    
    return user