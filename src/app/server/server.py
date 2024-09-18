from src.app.business.CommentService import CommentService
from src.app.business.PostService import PostService
from src.app.business.CommunityService import CommunityService
from flask import Flask, jsonify, request

from src.app.exceptions.CommentNotFoundException import CommentNotFoundException
from src.app.exceptions.PostNotFoundException import PostNotFoundException
from src.app.exceptions.CommunityAlreadyExistsException import CommunityAlreadyExistsException
from src.app.exceptions.CommunityNotFoundException import CommunityNotFoundException
# This is our Flask application. In this project, we will keep this file relatively empty
#  and move logic to the interface class or other classes
app = Flask(__name__)




# region Post Endpoints
@app.route('/api/community/<cid>/post/<id>', methods=['GET'])
def get_post(cid: str, id: str):
    try:
        post = PostService.get_post_by_id(cid, id)
        return post.to_json(), 200
    except PostNotFoundException:
        return jsonify({'error': 'Post not found'}), 404


@app.route('/api/community/<id>/post', methods=['POST'])
def create_post(id: str):
    try:
        post_data = request.json
        post_data['community'] = id
        post = PostService.create_post(post_data)
        return jsonify({'message': 'Post created successfully', 'post': post.to_json()}), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/community/<cid>/post/<id>', methods=['PUT'])
def update_post(cid: str, id: str):
    try:
        post_data = request.json
        post_data['id'] = id
        post_data['community'] = cid
        post = PostService.update_post(id, post_data)
        return jsonify({'message': 'Post updated successfully', 'post': post.to_json()}), 200
    except ValueError as e:
        return jsonify({'error': str(e)}), 400
    except PostNotFoundException:
        return jsonify({'error': 'Post not found'}), 404


@app.route('/api/community/<cid>/post/<id>', methods=['DELETE'])
def delete_post(cid: str, id: str):
    try:
        PostService.delete_post(id)
        return jsonify({'message': 'Post deleted successfully'}), 200
    except PostNotFoundException:
        return jsonify({'error': 'Post not found'}), 404
# endregion

# region Comment Endpoints
@app.route('/api/community/<cid>/post/<pid>/comments', methods=['GET'])
def get_post_comments(cid: str, pid: str):
    try:
        post = PostService.get_post_by_id(cid, pid)
        comments = post.get_comments()
        comments_json = [comment.to_json() for comment in comments]
        return jsonify({'comments': comments_json}), 200
    except PostNotFoundException:
        return jsonify({'error': 'Post not found'}), 404

@app.route('/api/community/<cid>/post/<pid>/comment/<id>', methods=['GET'])
def get_comment_by_id(cid: str, pid: str, id: str):
    try:
        comment = CommentService.get_comment_by_id(id)
        return comment.to_json(), 200
    except CommentNotFoundException:
        return jsonify({'error': 'Comment not found'}), 404


@app.route('/api/community/<cid>/post/<id>/comment', methods=['POST'])
def create_comment(cid: str, id: str):
    try:
        comment_data = request.json
        comment_data['post_id'] = id
        comment_data['community_id'] = cid
        comment = CommentService.create_comment(comment_data)
        return jsonify({'message': 'Comment created successfully', 'comment': comment.to_json()}), 201
    except PostNotFoundException:
        return jsonify({'error': 'Post not found'}), 404
    except CommentNotFoundException:
        return jsonify({'error': 'Comment not found'}), 404
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


@app.route('/api/community/<cid>/post/<pid>/comment/<id>', methods=['DELETE'])
def delete_comment(cid: str, pid: str, id: str):
    try:
        CommentService.delete_comment(id)
        return jsonify({'message': 'Comment deleted successfully'}), 200
    except CommentNotFoundException:
        return jsonify({'error': 'Comment not found'}), 404
    
@app.route('/api/community/create', methods=['POST'])
def create_community(): 
    try:
        community_data = request.json
        community = CommunityService.create_community(community_data)
        return jsonify({'message': 'Community created successfully', 'community': community.to_json()}), 201
    except CommunityAlreadyExistsException:
        return jsonify({'error': 'Community already exists'}), 400
    
@app.route('/api/community/<community_id>', methods=['GET'])
def get_community_by_id(community_id: str):
    try:
        community = CommunityService.get_community_by_id(community_id)
        return community.to_json(), 200
    except CommunityNotFoundException:
        return jsonify({'error': 'Community not found'}), 404

@app.route('/api/community/<community_id>', methods=['PUT'])
def update_community(community_id: str):

    try:
        community_data = request.json
        community_data['id'] = community_id # community_data['id'] is a string that should not be changed
        community = CommunityService.update_community(community_id,community_data)
        return jsonify({'message': 'Community updated successfully', 'community': community.to_json()}), 200
    except CommunityNotFoundException:
        return jsonify({'error': 'Community not found'}), 404
# endregion


if __name__ == '__main__':  # pragma: no cover.
    app.run(debug=True)
