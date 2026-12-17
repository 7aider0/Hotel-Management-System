from database.Connection import supabase
from database.storage import upload_person_photo
from database.storage import get_person_photo_url
from uuid import uuid4

TABLE = "persons"

def load_persons():

    response = supabase.table("persons").select("id, full_name, category, status, embedding").execute()
    print("---------------------")
    print(response.data)
    return response.data


# CREATE
def add_person(full_name, category, image_path):
    id = uuid4()
    upload_person_photo(id,image_path)
    image_url = get_person_photo_url(id)
    person = {
        "id": str(id),
        "full_name": full_name,
        "category": category,
        "status": "normal",
        "image_path": image_url
    }

    response = supabase.table(TABLE).insert(person).execute()

    return response.data


# READ
def get_all_persons():
    response = supabase.table(TABLE).select("*").execute()
    return response.data


# READ ONE
def get_person(person_id):
    response = supabase.table(TABLE).select("*").eq("id", person_id).execute()

    if response.data:
        return response.data[0]

    return None


# UPDATE
def update_person_status(person_id, new_status):

    response = supabase.table(TABLE).update({"status": new_status}).eq("id", person_id).execute()

    return response.data


# DELETE
def delete_person(person_id):

    response = supabase.table(TABLE).delete().eq("id", person_id).execute()
    return response.data