from src.app.business.PostService import PostService

from flask import Flask, jsonify, request

# This is our Flask application. In this project, we will keep this file relatively empty
#  and move logic to the interface class or other classes
app = Flask(__name__)


@app.route('/api/community/<cid>/post/<id>', methods=['GET'])
def get_post(cid: str, id: str):
    post = PostService.get_post_by_id(cid, id)
    if post is None:
        return jsonify({'error': 'Post not found'}), 404
    return post.to_json(), 200


@app.route('/api/community/<int:id>/post', methods=['POST'])
def create_post(id: str):
    try:
        post_data = request.json
        post_data['community'] = id
        post = PostService.create_post(post_data)
        return jsonify({'message': 'Post created successfully', 'id': post.id}), 201
    except ValueError as e:
        return jsonify({'error': str(e)}), 400


if __name__ == '__main__':
    app.run(debug=True)
