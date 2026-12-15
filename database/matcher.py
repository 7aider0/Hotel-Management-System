from database.Connection import supabase

def find_matching_faces(encoding):

    response = supabase.rpc(
        "match_faces",
        {
            "query_embedding": encoding.tolist(),
            "match_count": 5
        }
    ).execute()

    return response.data