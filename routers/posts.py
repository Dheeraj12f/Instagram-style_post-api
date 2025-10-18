# insta_clone_api/routers/posts.py

from fastapi import APIRouter, HTTPException, Depends
from schemas import PostCreate, Post, Like, Comment, User
from database import fake_posts_db, fake_likes_db, fake_comments_db
from dependencies import get_current_user

router = APIRouter()

@router.post("/posts/", response_model=Post)
def create_post(post: PostCreate, current_user: User = Depends(get_current_user)):
    post_id = len(fake_posts_db) + 1
    new_post = {"id": post_id, "text": post.text, "owner_id": current_user.id}
    fake_posts_db.append(new_post)
    return new_post

@router.get("/posts/", response_model=list[Post])
def get_all_posts():
    return fake_posts_db

@router.delete("/posts/{post_id}")
def delete_post(post_id: int, current_user: User = Depends(get_current_user)):
    post = next((p for p in fake_posts_db if p["id"] == post_id), None)
    if not post:
        raise HTTPException(status_code=404, detail="Post not found")
    if post["owner_id"] != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this post")
    fake_posts_db.remove(post)
    return {"message": "Post deleted successfully"}

@router.post("/like")
def like_post(like: Like, current_user: User = Depends(get_current_user)):
    if not any(p["id"] == like.post_id for p in fake_posts_db):
        raise HTTPException(status_code=404, detail="Post not found")
    fake_likes_db.append({"post_id": like.post_id, "user_id": current_user.id})
    return {"message": "Post liked"}

@router.post("/comment")
def comment_post(comment: Comment, current_user: User = Depends(get_current_user)):
    if not any(p["id"] == comment.post_id for p in fake_posts_db):
        raise HTTPException(status_code=404, detail="Post not found")
    fake_comments_db.append({
        "post_id": comment.post_id,
        "user_id": current_user.id,
        "text": comment.text
    })
    return {"message": "Comment added"}
