from database.Connection import supabase

TABLE = "reservations"

# One query: the reservation + its guest (persons) + its room (rooms)
SELECT = "*, persons(id, full_name, phone, face_status), rooms(number, type)"


# READ ALL
def list_reservations():
    response = (
        supabase.table(TABLE)
        .select(SELECT)
        .order("check_in", desc=True)
        .execute()
    )
    return response.data


# UPDATE STATUS (confirm, cancel, no_show, completed...)
def update_status(reservation_id, new_status):
    response = (
        supabase.table(TABLE)
        .update({"status": new_status})
        .eq("id", reservation_id)
        .execute()
    )
    return response.data


# ======================================================================
# New Reservation window
# ======================================================================
from datetime import date
from uuid import uuid4

ACTIVE = ["pending", "confirmed", "checked_in"]


# GUESTS (table persons)
def list_guests():
    response = (
        supabase.table("persons")
        .select("id, full_name, phone, passport, face_status")
        .eq("category", "client")
        .order("full_name")
        .execute()
    )
    return response.data


def create_guest(full_name, phone=None, passport=None):
    guest = {
        "id": str(uuid4()),
        "full_name": full_name,
        "category": "client",
        "status": "normal",
        "face_status": "missing",
        "phone": phone or None,
        "passport": passport or None,
    }
    response = supabase.table("persons").insert(guest).execute()
    return response.data[0]


def set_face_status(person_id, face_status):
    supabase.table("persons").update({"face_status": face_status}).eq("id", person_id).execute()


# ROOMS
def list_rooms():
    response = (
        supabase.table("rooms")
        .select("*")
        .eq("status", "available")
        .order("number")
        .execute()
    )
    return response.data


def busy_room_ids(check_in, check_out):
    """Rooms that already have an active reservation overlapping these dates."""
    response = (
        supabase.table(TABLE)
        .select("room_id")
        .in_("status", ACTIVE)
        .lt("check_in", check_out)
        .gt("check_out", check_in)
        .execute()
    )
    return {row["room_id"] for row in response.data}


# CREATE
def create_reservation(person_id, room_id, check_in, check_out, adults, children,
                       source, status, total, notes=None):
    today = date.today().strftime("%Y%m%d")
    prefix = f"R-{today}-"
    count = (
        supabase.table(TABLE).select("id", count="exact").like("code", prefix + "%").execute().count or 0
    )

    for attempt in range(5):
        reservation = {
            "code": f"{prefix}{count + 1 + attempt:03d}",
            "person_id": person_id,
            "room_id": room_id,
            "check_in": check_in,
            "check_out": check_out,
            "adults": adults,
            "children": children,
            "source": source,
            "status": status,
            "total": total,
            "paid": False,
            "notes": notes or None,
        }
        try:
            response = supabase.table(TABLE).insert(reservation).execute()
            return response.data[0]
        except Exception as error:
            text = str(error)
            if "no_double_booking" in text or "23P01" in text:
                raise ValueError("This room was just booked by someone else for these dates. Choose another room.")
            if "23505" in text or "duplicate key" in text:
                continue    # same code taken at the same moment: try the next number
            raise
    raise RuntimeError("Could not generate a reservation code. Try again.")
