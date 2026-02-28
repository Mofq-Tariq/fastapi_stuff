from fastapi import Response, status, HTTPException, Depends, APIRouter
from typing import List, Optional
from app import oauth2, schemas, models
from sqlalchemy.orm import Session
from app.database import get_db
from sqlalchemy import func

router = APIRouter(
    prefix='/posts',
    tags=['Posts']
)

@router.get('/', response_model=List[schemas.PostOut])
def get_posts(db : Session =Depends(get_db)
              ,limit: int = 10
              ,skip : int = 0
              ,search : Optional[str] = "") :
    # cursor.execute("""
    #                 Select * from posts
    #                 """)
    # posts=cursor.fetchall()
    #print(search)
    #posts = db.query(models.Post).filter(models.Post.title.contains(search)).limit(limit).offset(max(skip,0)).all()

    posts = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id , isouter=True).group_by(models.Post.id).filter(
            models.Post.title.contains(search)).limit(limit).offset(max(skip, 0)).all()
    return posts

@router.post('/',status_code=status.HTTP_201_CREATED, response_model=schemas.Post)
def create_post(post : schemas.PostCreate , db : Session = Depends(get_db),
                 current_user : int = Depends(oauth2.get_current_user)) :
    # cursor.execute("""
    #                INSERT INTO posts (title, content, published)
    #                VALUES (%s, %s, %s)
    #                RETURNING *
    #                """,(post.title, post.content, post.publish)) # the %s , to avoid sql injection

    # # to have the inserted row
    # new_post=cursor.fetchone()

    # # to commit the change in the DB
    # conn.commit()

    # print(current_user.email)

    new_post = models.Post(owner_id = current_user.id, **post.model_dump())



    db.add(new_post)
    db.commit()
    db.refresh(new_post)

    return new_post

@router.get("/{id}", response_model=schemas.PostOut)
def get_post(id: int, db : Session = Depends(get_db)):
    
    # cursor.execute("""
    #     select * from posts
    #     where id = %s
    # """, (str(id),))

    # post = cursor.fetchone()

    post = db.query(models.Post, func.count(models.Vote.post_id).label("votes")).join(
        models.Vote, models.Vote.post_id == models.Post.id , isouter=True).group_by(models.Post.id).filter(
            models.Post.id == id 
        ).first() 
       
    if post is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Post with id: {id} was not found"
        )
    return post

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_post(id: int, db : Session = Depends(get_db),
                current_user : int = Depends(oauth2.get_current_user)):
    # cursor.execute("""
    #     DELETE FROM posts 
    #     WHERE id=%s
    #     RETURNING *
    # """, (str(id),))

    # deleted_post = cursor.fetchone()

    # conn.commit()

    post = db.query(models.Post).filter(models.Post.id == id)

    if post.first() is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"post with this id : {id} does not exist"
        )
    
    if post.first().owner_id != current_user.id : 
        raise HTTPException(
            status_code = status.HTTP_403_FORBIDDEN,
            detail = "Not autharized to perform requested action"
        )

    post.delete(synchronize_session=False)
    db.commit()
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.put("/{id}", response_model=schemas.Post)
def update_post(id: int, post: schemas.PostCreate, db : Session = Depends(get_db),
                current_user : int = Depends(oauth2.get_current_user)):
    # cursor.execute("""
    #     UPDATE posts SET title=%s, content=%s , published=%s 
    #     WHERE id=%s
    #     RETURNING *
    # """,(post.title, post.content, post.publish, id))

    # updated_post=cursor.fetchone()

    # conn.commit()

    post_query = db.query(models.Post).filter(models.Post.id == id)

    post_place = post_query.first()
    if post_place is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="post with this id does not exist",
        )
    
    if post_place.owner_id != current_user.id : 
        raise HTTPException(
            status_code = status.HTTP_403_FORBIDDEN,
            detail = "Not autharized to perform requested action"
        )

    post_query.update(post.model_dump(), synchronize_session=False)

    db.commit()
    
    return post_query.first()

# to see some auto documentaion on the FASTAPI go to -> http://127.0.0.1:8000/docs
# or http://127.0.0.1:8000/redoc