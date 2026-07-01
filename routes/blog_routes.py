from flask import Blueprint, request, jsonify

from database.db import db
from models.blog_model import Blog

blog_bp = Blueprint("blog_bp", __name__)


@blog_bp.route("/blogs", methods=["POST"])
def create_blog():

    data = request.get_json()

    if not data:
        return jsonify({
            "success": False,
            "message": "Request body must be JSON"
        }), 400

    title = data.get("title")
    description = data.get("description")
    author = data.get("author")
    category = data.get("category")

    if not title:
        return jsonify({
            "success": False,
            "message": "Title is required"
        }), 400

    if not description:
        return jsonify({
            "success": False,
            "message": "Description is required"
        }), 400

    if not author:
        return jsonify({
            "success": False,
            "message": "Author is required"
        }), 400

    if not category:
        return jsonify({
            "success": False,
            "message": "Category is required"
        }), 400

    blog = Blog(
        title=title,
        description=description,
        author=author,
        category=category
    )

    db.session.add(blog)
    db.session.commit()

    return jsonify({
        "success": True,
        "message": "Blog created successfully",
        "data": {
            "id": blog.id,
            "title": blog.title,
            "description": blog.description,
            "author": blog.author,
            "category": blog.category,
            "created_at": blog.created_at
        }
    }), 201