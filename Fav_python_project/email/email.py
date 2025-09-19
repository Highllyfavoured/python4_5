import streamlit as st
import re
# Email slicer
email = input("Enter your email: ").lower()     # get user email

username, domain = email.split('@')     # split email into user name and domain

print(f"Username: {username}, Domain: {domain}")  # Prints extracted username and domain