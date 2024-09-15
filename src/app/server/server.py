from src.app.business.PostService import PostService

from flask import Flask, jsonify, request

# This is our Flask application. In this project, we will keep this file relatively empty
#  and move logic to the interface class or other classes
app = Flask(__name__)


#region Post Endpoints
@app.route('/api/community/<cid>/post/<id>', methods=['GET'])
def get_post(cid: str, id: str):
    post = PostService.get_post_by_id(cid, id)
    if post is None:
        return jsonify({'error': 'Post not found'}), 404
    return post.to_json(), 200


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
    except KeyError as e:
        return jsonify({'error': str(e)}), 404


@app.route('/api/community/<cid>/post/<id>', methods=['DELETE'])
def delete_post(cid: str, id: str):
    if PostService.delete_post(id):
        return jsonify({'message': 'Post deleted successfully'}), 200
    return jsonify({'error': 'Post not found'}), 404


#endregion

if __name__ == '__main__':
    app.run(debug=True)
