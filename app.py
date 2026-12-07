from flask import Flask, render_template_string, request, redirect, url_for, flash, send_from_directory
import os

app = Flask(__name__, static_folder='.', static_url_path='')
app.secret_key = 'supersecretkey'

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="sk">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Inštitút psychológie, sociálnej práce a spirituality</title>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&family=Plus+Jakarta+Sans:wght@300;400;500;600&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-color: #faf9f6;
            --card-bg: