from flask import Flask, request, jsonify
import json
import os
from datetime import date, datetime
from ..models.Community import Community  # Relative import

app = Flask(__name__)

# Path to the JSON file where communities will be stored
COMMUNITY_DATA_FILE = os.path.join('src', 'app', 'data', 'communities.json')
print("COMMUNITY_DATA_FILE:", COMMUNITY_DATA_FILE)

# Helper function for JSON serialization of datetime objects
def json_serial(obj):
    """JSON serializer for objects not serializable by default json code"""
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    raise TypeError(f"Type {type(obj)} not serializable")

# Helper function to load communities from the JSON file
def load_communities():
    if os.path.exists(COMMUNITY_DATA_FILE):
        with open(COMMUNITY_DATA_FILE, 'r') as f:
            return json.load(f)
    return []

# Helper function to save communities to the JSON file
def save_communities(communities):
    with open(COMMUNITY_DATA_FILE, 'w') as f:
        json.dump(communities, f, default=json_serial, indent=4)

# Route to create a new community (FR-3.1)
@app.route('/communities', methods=['POST'])
def create_community():
    # Get data from request
    data = request.get_json()

    # Validate required fields
    name = data.get('name')
    description = data.get('description', '')
    tags = data.get('tags', [])
    admins = data.get('admins', [])
    members = data.get('members', [])
    posts = data.get('posts', [])

    if not name or not description or not tags:
        return jsonify({'error': 'Missing required fields'}), 400

    # Create new community object
    new_community = Community(name, description, tags, admins, members, posts)

    # Load current communities, add the new one, and save to file
    communities = load_communities()
    communities.append(new_community.to_dict())
    save_communities(communities)

    return jsonify(new_community.to_dict()), 201

# Route to retrieve a community by name or tag
@app.route('/communities/search', methods=['GET'])
def search_communities():
    # Get query parameters
    name = request.args.get('name')
    tag = request.args.get('tag')
    uid = request.args.get('uid')

    # Load current communities
    communities = load_communities()

    # Filter communities by name, uid, or tag
    filtered_communities = [
        community for community in communities
        if (name and community['name'] == name) or (tag and tag in community['tags']) or (uid and community['uid'] == uid)
    ]

    return jsonify(filtered_communities), 200

# Route to update a community (PATCH method)
@app.route('/communities/<uid>', methods=['PATCH'])
def update_community(uid):
    # Get data from request
    data = request.get_json()

    # Load current communities
    communities = load_communities()

    # Find the community to update
    community = next((c for c in communities if c['uid'] == uid), None)
    if not community:
        return jsonify({'error': 'Community not found'}), 404

    # Update community attributes
    for key, value in data.items():
        if key == 'tags' and isinstance(value, list):
            community[key].extend(value)  # Append new tags to existing tags
        else:
            community[key] = value

    # Save updated communities to file
    save_communities(communities)

    return jsonify(community), 200

# Main entry point for running the app
if __name__ == '__main__':
    app.run(debug=True)