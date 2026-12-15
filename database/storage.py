
from database.Connection import supabase

BUCKET = "hotel-faces"


# UPLOAD
def upload_person_photo(person_id, image_path):

    file_path = f"Clients/{person_id}.png"

    with open(image_path, "rb") as image:

        supabase.storage.from_(BUCKET).upload(
            path=file_path,
            file=image,
            file_options={
                "content-type": "image/png"
            }
        )

    return file_path


# DOWNLOAD
def download_person_photo(person_id, destination):

    file_path = f"Clients/{person_id}.png"

    image_data = supabase.storage.from_(
        BUCKET
    ).download(file_path)

    with open(destination, "wb") as image:
        image.write(image_data)


# DELETE
def delete_person_photo(person_id):

    file_path = f"Clients/{person_id}.png"

    supabase.storage.from_(BUCKET).remove([
        file_path
    ])


# SIGNED URL
def get_person_photo_url(person_id):

    file_path = f"Clients/{person_id}.png"

    result = supabase.storage.from_(
        BUCKET
    ).create_signed_url(file_path, 3600)

    return result["signedURL"]
