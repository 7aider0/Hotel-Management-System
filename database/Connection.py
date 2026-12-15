import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

URL = os.getenv("SUPABASE_URL")
KEY = os.getenv("SUPABASE_KEY")

if not URL or not KEY:
    raise ValueError("Supabase credentials are missing!")

supabase = create_client(URL, KEY)

#response = supabase.table("persons").select("*").execute()
#print(response.data)
