import streamlit as st
import pandas as pd
import os
import hashlib

USER_FILE = "users.csv"

# Create user file if not exists
if not os.path.exists(USER_FILE):
    df = pd.DataFrame(columns=[
        "full_name",
        "username",
        "email",
        "phone",
        "password"
    ])
    df.to_csv(USER_FILE, index=False)


def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()


def register_user(full_name, username, email, phone, password):
    df = pd.read_csv(USER_FILE)

    if email in df["email"].values:
        return False, "Email already exists!"

    new_user = pd.DataFrame({
        "full_name": [full_name],
        "username": [username],
        "email": [email],
        "phone": [phone],
        "password": [hash_password(password)]
    })

    df = pd.concat([df, new_user], ignore_index=True)
    df.to_csv(USER_FILE, index=False)

    return True, "Registration Successful!"


def login_user(email, password):
    df = pd.read_csv(USER_FILE)

    user = df[
        (df["email"] == email) &
        (df["password"] == hash_password(password))
    ]

    return not user.empty