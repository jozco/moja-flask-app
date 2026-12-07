from flask import Flask, render_template_string, request, redirect, url_for, flash, send_from_directory
import os

app = Flask(__name__, static_folder='.', static