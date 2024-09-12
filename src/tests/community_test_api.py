import requests
import json

# Define the base URL for the API endpoint
base_url = "http://127.0.0.1:5000/communities"

# Create the payload for the POST request
payload = json.dumps({
    "name": "Test Community - 3",
    "description": "Test description",
    "tags": ["test", "love", "life", "coding", "godzilla"],
    "posts": [
        "My first post", 
        "My second post", 
        "My struggle", 
        "My success", 
        "My failure"
    ],
    "members": ["ghettoboy69", "johndoe", "janedoe"],
    "admins": ["ghettoboy69"]
})

# Define the headers for the requests
headers = {
    'Content-Type': 'application/json'
}

# Send the POST request to create a new community
response = requests.post(base_url, headers=headers, data=payload)
print("POST Request:")
print ("\n-----POST------")
print(response.status_code)
print(response.text)
print("----------------")
# Extract the community ID from the response for further requests
community_id = response.json().get('uid')

# Define the URL for the GET request
get_url = f"{base_url}/search?uid={community_id}"

# Send the GET request to retrieve the created community
response = requests.get(get_url, headers=headers)
print("\nGET Request:")
print("\n-------GET--------")
print(response.status_code)
print(response.text)

print("")

# Create the payload for the PATCH request to update the community
update_payload = json.dumps({
    "description": "Updated description",
    "tags": ["updated", "tags"]
})

# Define the URL for the PATCH request
patch_url = f"{base_url}/{community_id}"

# Send the PATCH request to update the community
response = requests.patch(patch_url, headers=headers, data=update_payload)
print("\n------PATCH-------")
print("\nPATCH Request:")
print(response.status_code)
print(response.text)