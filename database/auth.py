from database.Connection import supabase


def login_employee(email, password):

    response = supabase.auth.sign_in_with_password({
        "email": email,
        "password": password
    })

    if response.session is None:
        raise Exception("Login failed: no session returned")

    print("Employee logged in successfully!")

    print("User ID:", response.user.id)

    return response.user



def logout_employee():

    supabase.auth.sign_out()

    print("Employee logged out!")



def get_session():
    session = supabase.auth.get_session()

    if session:
        print("Authenticated!")
        print("Access token:", session.access_token[:20], "...")
    else:
        print("Not authenticated!")

#login_employee("hayderhajali53@gmail.com","Admin Admin")
#get_session()
